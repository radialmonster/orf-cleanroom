#!/usr/bin/env python3
"""Compare controlled 12/14-bit High Res pairs and their ORI companions (#949).

Reads container metadata and aggregate payload sizes only, without decoding.
Two original clean-room MakerNote readers must agree on each supported value.
The declared-strip reader and TIFF reader must extract identical payload bytes.
Input labels are supplied by the contributor; no paths, hashes, times, serials
or GPS are printed. File availability and publication permission are separate.
Coordinates, bitstream grammar, tag meanings and a decoder are not established.
"""
import argparse
from fractions import Fraction
import hashlib
import json
import os
from pathlib import Path
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from makernote_codec_tags import measure as original_measure
from makernote_prefix_audit import metadata, WANTED
from manifest_rows import public_cc0_records
from orf_active_area import read_ifd
from orf_signature import Tiff
from strip_start_audit import independent_strips

FIXED_TAGS = list(range(0x0640, 0x064a)) + list(range(0x0650, 0x0653))
FIXED_VECTOR = [0, 5, 0, 2, 5, 4, 3, 2, 3, 4, 7, 15, 12]


def standard_value(entry, order):
    if entry is None:
        return None
    kind, count, raw, value = entry
    if kind == 2:
        return raw.rstrip(b'\0 ').decode('ascii', 'replace')
    if kind in (5, 10) and count == 1 and len(raw) == 8:
        byteorder = 'little' if order == '<' else 'big'
        a = int.from_bytes(raw[:4], byteorder, signed=kind == 10)
        b = int.from_bytes(raw[4:], byteorder, signed=kind == 10)
        return str(Fraction(a, b)) if b else None
    if isinstance(value, tuple):
        return value[0] if len(value) == 1 else list(value)
    return value


def context(data):
    t = Tiff(data)
    root = read_ifd(data, t.e, t.u32(4))
    pointer = standard_value(root.get(0x8769), t.e)
    if not isinstance(pointer, int):
        raise ValueError('missing_exif_pointer')
    exif = read_ifd(data, t.e, pointer)
    fields = {'exposure':0x829a, 'aperture':0x829d, 'iso':0x8827,
              'exposure_program':0x8822, 'focal_length':0x920a,
              'exposure_bias':0x9204, 'white_balance':0xa403}
    result = {k:standard_value(exif.get(tag), t.e) for k,tag in fields.items()}
    result.update(model=standard_value(root.get(0x110), t.e),
                  firmware=standard_value(root.get(0x131), t.e))
    return result


def literal_zeros(payload):
    for i, value in enumerate(payload):
        if value:
            return 8*i + len(format(value, '08b').split('1', 1)[0])
    return None


def measure(data):
    first = original_measure(data)
    geometry, payload = independent_strips(data)
    spans = [(at, at+n) for at,n in zip(geometry['strip_offsets'], geometry['strip_byte_counts'])]
    wanted = {k:list(v) for k,v in WANTED.items()}
    wanted[0x2040] += [0x0614, 0x0615]
    second = metadata(data, spans, wanted)
    if second['status'] != 'ok':
        raise ValueError('independent_metadata_unavailable')
    values = {}
    for parent, tags in wanted.items():
        directory = second['paths']['%04x' % parent]
        if directory['status'] != 'ok':
            raise ValueError('independent_directory_unavailable')
        for tag in tags:
            item = directory['tags']['%04x' % tag]
            if item['status'] == 'absent':
                value = None
            elif item['status'] == 'ok':
                value = item['values'][0] if len(item['values']) == 1 else item['values']
            else:
                raise ValueError('unsupported_metadata_value')
            key = '%04x/%04x' % (parent, tag)
            values[key] = value
            if key in first['tags'] and first['tags'][key] != value:
                raise ValueError('metadata_readers_disagree')
    t = Tiff(data)
    best = max(t.all_ifds(), key=lambda d:sum(d.get(0x117) or [0]))
    other_payload = b''.join(data[at:at+n] for at,n in zip(best[0x111], best[0x117]))
    if other_payload != payload:
        raise ValueError('payload_readers_disagree')
    zeros = literal_zeros(payload)
    if zeros != first['leading_zero_bits']:
        raise ValueError('prefix_readers_disagree')
    active = [values['2040/0614'], values['2040/0615']]
    stored = [geometry['width'], geometry['height']]
    vector = [values['2040/%04x' % tag] for tag in FIXED_TAGS]
    return {'file_bytes':len(data), 'payload_bytes':len(payload),
            'stored_dimensions':stored, 'active_dimensions':active,
            'bits_per_stored_site':len(payload)*8/(stored[0]*stored[1]),
            'bits_per_active_site':len(payload)*8/(active[0]*active[1]),
            'initial_zero_bits':zeros, 'strip_count':geometry['strip_count'],
            'strip_offset':geometry['strip_offsets'][0],
            'strip_end_at_eof':geometry['strip_offsets'][-1]+geometry['strip_byte_counts'][-1] == len(data),
            'tags':values, 'fixed_vector':vector, 'fixed_vector_matches_949':vector == FIXED_VECTOR,
            'prefix_tag_equality':zeros == 8*values['2040/0653']-1,
            'context':context(data), 'cross_checks':'agree'}


def compare_pair(low, high):
    return {'same_context':low['context'] == high['context'],
            'same_active_dimensions':low['active_dimensions'] == high['active_dimensions'],
            'payload_change_bytes':high['payload_bytes']-low['payload_bytes'],
            'payload_change_percent':100*(high['payload_bytes']/low['payload_bytes']-1),
            'different_tag_paths':[k for k in low['tags'] if low['tags'][k] != high['tags'][k]]}


def checked_measure(data, records):
    if records is not None and hashlib.sha256(data).hexdigest() not in records:
        raise ValueError('input_hash_not_in_retained_CC0_records')
    return measure(data)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--pair', nargs=5, action='append', required=True,
                   metavar=('LABEL','LOW_ORF','HIGH_ORF','LOW_ORI','HIGH_ORI'))
    p.add_argument('--records', help='caller-verified public CC0 provenance; checks each complete input hash')
    args = p.parse_args()
    records = public_cc0_records(args.records) if args.records else None
    result = []
    for label, *paths in args.pair:
        if not label or not label.isprintable() or '/' in label or '\\' in label:
            p.error('invalid anonymous label')
        rows = [checked_measure(Path(path).read_bytes(), records) for path in paths]
        low, high, low_ori, high_ori = rows
        result.append({'pair':label, 'orf_12':low, 'orf_14':high,
                       'ori_from_12':low_ori, 'ori_from_14':high_ori,
                       'orf_comparison':compare_pair(low, high),
                       'ori_comparison':compare_pair(low_ori, high_ori)})
    print(json.dumps({'pairs':result, 'scope':'container, metadata and literal prefix; no pixel decode'}, indent=2, allow_nan=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
