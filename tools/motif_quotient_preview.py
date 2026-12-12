"""Compare candidate quotient contrast with embedded camera JPEG contrast.

Use one input's verified CC0 name and SHA-256 from a JSON provenance file.
Read the single root-IFD strip and use the literal bit-40 capped k=5 candidate.
Ordinary words contribute their quotient and capped words contribute zero.

Measure a fixed 24x24 grid with nominal coordinates, a piecewise projection
between aligned motifs, and a linear projection matching the first and last
motifs. The piecewise rule rounds each motif gap to the nearest whole number
of declared widths. Keep positive spans with error at most W/4. Compare
absolute horizontal and vertical edge contrasts against the largest baseline
camera JPEG, using identical source words and a common grid support mask.
The only translation controls are one grid cell in each cardinal direction.

The JPEG describes the camera rendering. The outputs are aggregate scores,
not raw values or independently established sensor coordinates.
"""
import argparse
from bisect import bisect_right
from hashlib import sha256
import json
import math
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import jpeg_dc
from motif_interior_probe import MOTIF, OCTETS
from strip_start_audit import independent_strips

GRID = 24


def quotients(payload, width, height):
    bits = "".join(OCTETS[b] for b in payload)
    at = bits.index("1") + 1
    if at != 40:
        raise ValueError("unsupported_start_marker")
    values = bytearray(width * height)
    anchors = []
    for ordinal in range(len(values)):
        first = bits.find("1", at, at + 12)
        end = at + 24 if first < 0 else first + 6
        if end > len(bits):
            raise ValueError("candidate_short_of_declared_count")
        if ordinal >= 2 * width and MOTIF.match(bits, at):
            anchors.append(ordinal)
        values[ordinal] = 0 if first < 0 else first - at
        at = end
    return values, anchors


def add_span(values, source, length, target, span, width, height, sums, counts, xc, yc):
    if target < 0 or target + span > width * height:
        return
    stop = target + span
    p = target
    while p < stop:
        row, col = divmod(p, width)
        gx = bisect_right(xc, col) - 1
        gy = bisect_right(yc, row) - 1
        edge = min(stop, row * width + xc[gx + 1])
        lo = source + ((p - target) * length + span - 1) // span
        hi = source + ((edge - target) * length + span - 1) // span
        key = gy * GRID + gx
        sums[key] += sum(values[lo:hi])
        counts[key] += hi - lo
        p = edge


def compare_grids(values, anchors, width, height):
    modes = [([0] * GRID ** 2, [0] * GRID ** 2) for _ in range(3)]
    xc = [i * width // GRID for i in range(GRID + 1)]
    yc = [i * height // GRID for i in range(GRID + 1)]
    if not anchors:
        return modes, 0, 0
    target = anchors[0]
    full_length = anchors[-1] - anchors[0]
    if full_length <= 0:
        return modes, 0, 0
    total_periods = sum((b - a + width // 2) // width for a, b in zip(anchors, anchors[1:]))
    linear_span = total_periods * width
    included = pairs = 0
    for a, b in zip(anchors, anchors[1:]):
        span = (b - a + width // 2) // width * width
        linear_a = anchors[0] + (a - anchors[0]) * linear_span // full_length
        linear_b = anchors[0] + (b - anchors[0]) * linear_span // full_length
        if (span >= width and abs(b - a - span) <= width // 4 and
                target + span <= width * height and 0 <= linear_a < linear_b <= width * height):
            add_span(values, a, b - a, a, b - a, width, height, *modes[0], xc, yc)
            add_span(values, a, b - a, target, span, width, height, *modes[1], xc, yc)
            add_span(values, a, b - a, linear_a, linear_b - linear_a, width, height, *modes[2], xc, yc)
            included += b - a
            pairs += 1
        target += span
    assert sum(modes[0][1]) == included == sum(modes[1][1]) == sum(modes[2][1])
    return modes, included, pairs


def corr(x, y):
    if len(x) < 2:
        return None
    a = sum(x) / len(x)
    b = sum(y) / len(y)
    xa = [v - a for v in x]
    yb = [v - b for v in y]
    d = math.sqrt(sum(v * v for v in xa) * sum(v * v for v in yb))
    return None if not d else round(sum(p * q for p, q in zip(xa, yb)) / d, 7)


def camera_grid(raw):
    preview = jpeg_dc.find_preview(raw)
    if preview is None:
        return None, None
    _, offset, _, width, height = preview
    wb, hb, dc = jpeg_dc.decode(raw, offset)
    nx, ny = width // 8, height // 8
    if min(nx, ny) < GRID or wb < nx or hb < ny:
        return None, None
    grid = []
    for gy in range(GRID):
        y0, y1 = gy * ny // GRID, (gy + 1) * ny // GRID
        for gx in range(GRID):
            x0, x1 = gx * nx // GRID, (gx + 1) * nx // GRID
            total = sum(sum(dc[y * wb + x0:y * wb + x1]) for y in range(y0, y1))
            grid.append(total / ((x1 - x0) * (y1 - y0)))
    mean = sum(grid) / len(grid)
    sd = math.sqrt(sum((v - mean) ** 2 for v in grid) / len(grid))
    return grid, sd


def scores(modes, camera, min_count):
    weights = [count for _, count in modes]
    means = [[s / n if n else 0 for s, n in zip(total, count)] for total, count in modes]
    offsets = {"identity": (0, 0), "left": (-1, 0), "right": (1, 0),
               "up": (0, -1), "down": (0, 1)}
    samples = {}
    for name, (dx, dy) in [("horizontal", (1, 0)), ("vertical", (0, 1))]:
        pairs = []
        for y in range(1, GRID - 1 - dy):
            for x in range(1, GRID - 1 - dx):
                a = y * GRID + x
                b = (y + dy) * GRID + x + dx
                shifted = [(a + tx + GRID * ty, b + tx + GRID * ty)
                           for tx, ty in offsets.values()]
                if all(weight[k] >= min_count for weight in weights
                       for pair in shifted for k in pair):
                    pairs.append((a, b))
        target = [abs(camera[a] - camera[b]) for a, b in pairs]
        samples[name] = {
            "edges": len(pairs),
            **{label: {shift: corr([abs(means[i][a + tx + GRID * ty] -
                                       means[i][b + tx + GRID * ty]) for a, b in pairs], target)
                       for shift, (tx, ty) in offsets.items()}
               for i, label in enumerate(("nominal", "remapped", "linear"))},
        }
    return samples


def measure(raw):
    geometry, payload = independent_strips(raw)
    if geometry["root_ifd"] != geometry["selected_ifd"] or geometry["strip_count"] != 1:
        raise ValueError("requires_one_root_ifd_strip")
    width, height = geometry["width"], geometry["height"]
    camera, sd = camera_grid(raw)
    result = {"width": width, "height": height, "camera_grid_sd": sd}
    if camera is None or sd < 1:
        result["status"] = "insufficient_camera_preview"
        return result
    values, anchors = quotients(payload, width, height)
    modes, included, pairs = compare_grids(values, anchors, width, height)
    min_count = max(1, width * height * 2 // (5 * GRID ** 2))
    result.update({"status": "ok", "anchors": len(anchors), "pairs": pairs,
                   "supported_source_words": included, "min_bin_count": min_count,
                   **scores(modes, camera, min_count)})
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("provenance", type=Path, help="JSON list of verified public sample records")
    parser.add_argument("files", type=Path, nargs="+")
    args = parser.parse_args()
    roster = {row["name"]: row for row in json.loads(args.provenance.read_text(encoding="utf-8"))}
    failed = False
    for path in args.files:
        result = {"file": path.name}
        try:
            record = roster[path.name]
            if record["licence"] != "CC0" or path.stat().st_size > 128 * 1024 * 1024:
                raise ValueError("sample_outside_cc0_or_size_contract")
            raw = path.read_bytes()
            digest = sha256(raw).hexdigest()
            if digest != record["sha256"]:
                raise ValueError("sample_hash_mismatch")
            result.update(sha256=digest, **measure(raw))
        except (KeyError, IndexError, OSError, ValueError) as exc:
            failed = True
            result.update(status="unsupported", error=type(exc).__name__)
        print(json.dumps(result), flush=True)
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
