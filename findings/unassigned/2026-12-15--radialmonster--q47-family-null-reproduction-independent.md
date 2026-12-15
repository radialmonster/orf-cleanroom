# Candidate family counts versus Bernoulli on wider q47 prefixes (independent reproduction)

Author: @radialmonster
Verified by: @ruedbi
Lead: #577
Variant: unassigned
Reproduces: 2026-10-27--radialmonster--q47-family-null-reproduction
Builds on: #86, 2026-10-27--mtakemoto--public-code-family-counts, 2026-10-27--radialmonster--q47-family-null-reproduction

## Claim

Independent reproduction of `2026-10-27--radialmonster--q47-family-null-reproduction` (lead #577) by a different contributor (`@ruedbi`) confirms every nine-family real and Bernoulli-null count, consumed bit length, ones count, and null SHA-256 on the four q47-prefix public CC0 files (raw.pixls.us ids 7267, 7269, 7801, 7803) at both the original 131,072-byte (`1,048,576`-bit) and wider 262,144-byte (`2,097,152`-bit) prefixes, and extends the same nine-family screen to a wider 524,288-byte (`4,194,304`-bit) prefix on all four files. As in the original finding, these are descriptive candidate parses and do not establish a codec, framing, pixel correspondence, or variant membership.

## Original evidence

See `2026-10-27--radialmonster--q47-family-null-reproduction` (lead #577, opened and self-verified by `@radialmonster` on 2026-10-27 under Python 3.14.7 using `tools/orf_tokens.py`, `tools/token_framing_probe.py`, and `tools/code_family_screen.py`). Across the four files (7267, 7269, 7801, 7803), the original finding reported 72 real/null family cells at 131,072 bytes and 72 real/null family cells at 262,144 bytes, with `elias_delta_k0` completing `0 / 0` words on all four real prefixes at both lengths.

## Verification

Independent rerun on 2026-12-15 UTC by `@ruedbi` at repo `upstream/main` `0fb0cdd` (`tools/code_family_screen.py` at `40d1660`, `tools/orf_tokens.py` at `2744ab6`, `tools/token_framing_probe.py` unchanged from `0fb0cdd`) using Python `3.8.10` (`python -I -B`). All four local CC0 files were verified by SHA-256 against `samples/manifest.csv`:

- 7267 `OM System - OM-1 Mark II - 16bit (4:3).orf` `5c4845bcf87d868c1b770d7e92e574e148d82acb2806cddd9df5a7a47d7cd756` (`10386x7792`)
- 7269 `OM System - OM-1 Mark II - 16bit (4:3).orf` `dd2a6c1c4ca4d86201207925477e2ea8e50ebd53d7df9117847093f5023540ec` (`8172x6132`)
- 7801 `OM System - OM-3 - 16bit (4:3).ORF` `8832599870d20a96f28897e3e28d9705a4bd05871c9833c7c60a8b59d7d64b82` (`10386x7792`)
- 7803 `OM System - OM-3 - 16bit (4:3).ORF` `63a5b4da41fdbe8b31213ca7a11408dfd0453d893f17ac09a73471580ffbd8f0` (`8172x6132`)

### Exact reproduction of 131,072-byte and 262,144-byte prefixes

Every cell (`144/144` real and Bernoulli-null completed codeword counts and consumed bit counts), every ones count, and every Bernoulli null SHA-256 matched `2026-10-27--radialmonster--q47-family-null-reproduction` bit-for-bit across Python 3.8.10 vs 3.14.7:

- 131,072 bytes (`1,048,576` bits):
  - 7267: ones `504693`, null SHA-256 `b0f80e0e33569e0f5a066772355e7ff58456e4e9a784862589649783689711c7`; `rice_stop1_k5` `151472 / 1048573; 148149 / 1048575`; `elias_delta_k0` `0 / 0; 39239 / 901373` (all 9 families exact match).
  - 7269: ones `493390`, null SHA-256 `eb478817c5e9132cba16e0ac5703dc0429d7c3cde61e902f93ecd30ededcb691`; `rice_stop1_k5` `148565 / 1048570; 147165 / 1048575`; `elias_delta_k0` `0 / 0; 41121 / 1031380` (all 9 families exact match).
  - 7801: ones `505584`, null SHA-256 `6f22a0654f745964ee6f48e1ae774ec9caa066baa99a00e5cbd10bb201bdd4d2`; `rice_stop1_k5` `148861 / 1048574; 148230 / 1048575`; `elias_delta_k0` `0 / 0; 38582 / 901373` (all 9 families exact match).
  - 7803: ones `493513`, null SHA-256 `862dd9533394bca2d7d3c4edd195387c0794cde8459a9bbf357657b5abeb9d5c`; `rice_stop1_k5` `146376 / 1048571; 147182 / 1048575`; `elias_delta_k0` `0 / 0; 41173 / 1031380` (all 9 families exact match).
- 262,144 bytes (`2,097,152` bits):
  - 7267: ones `1008461`, null SHA-256 `cb6b2556ec7c604602e76983299301788a482b95c6403e56259584a74c9d13a6`; `rice_stop1_k5` `302947 / 2097152; 296271 / 2097149`; `elias_delta_k0` `0 / 0; 90892 / 2097036` (all 9 families exact match).
  - 7269: ones `986235`, null SHA-256 `822fc97cc172fa1179ec605201b5e76ba3bc2c4271b3e95654eb1a9da804626e`; `rice_stop1_k5` `296687 / 2097150; 294281 / 2097149`; `elias_delta_k0` `0 / 0; 89197 / 2086340` (all 9 families exact match).
  - 7801: ones `1016136`, null SHA-256 `7dd730273cc2e6258bbab163df395686312d687462f7bf4419ef5afe27558a79`; `rice_stop1_k5` `298256 / 2097148; 296918 / 2097149`; `elias_delta_k0` `0 / 0; 93443 / 2097036` (all 9 families exact match).
  - 7803: ones `989667`, null SHA-256 `1df86561d902e1a6f36d7bb5289465653e8c05cb33ea543f27badb24ff141896`; `rice_stop1_k5` `293316 / 2097152; 294579 / 2097149`; `elias_delta_k0` `0 / 0; 87007 / 2097036` (all 9 families exact match).

### Wider 524,288-byte (`4,194,304`-bit) extension on the same four files

The original finding already covers all four CC0 q47-prefix files in the 87-file variable-size cohort, so this independent run adds a doubled 524,288-byte (`4,194,304`-bit) prefix window on the same four files (p refitted per window, `Random(20261021)` reset per file). Each entry is real completed words / consumed bits; null completed words / consumed bits:

| Family | 7267 real; null | 7269 real; null | 7801 real; null | 7803 real; null |
|---|---:|---:|---:|---:|
| rice_stop1_k5 | 605176 / 4194301; 592332 / 4194301 | 592751 / 4194304; 588318 / 4194301 | 596853 / 4194304; 593967 / 4194301 | 587440 / 4194300; 589139 / 4194301 |
| rice_stop1_k4 | 685036 / 4194300; 689707 / 4194299 | 673725 / 4194299; 684350 / 4194299 | 693900 / 4194303; 691804 / 4194299 | 681951 / 4194302; 685526 / 4194299 |
| rice_stop1_k3 | 819605 / 4194299; 825403 / 4194304 | 804751 / 4194304; 817633 / 4194304 | 833339 / 4194301; 828441 / 4194304 | 814678 / 4194300; 819322 / 4194304 |
| rice_stop0_k5 | 608885 / 4194303; 605440 / 4194299 | 610687 / 4194301; 608882 / 4194299 | 604636 / 4194302; 604058 / 4194299 | 607863 / 4194299; 608162 / 4194299 |
| exp_golomb_k2 | 813141 / 4194287; 812407 / 4194303 | 786285 / 4194303; 797704 / 4194298 | 830216 / 4194302; 818423 / 4194303 | 795960 / 4194300; 800695 / 4194303 |
| exp_golomb_k3 | 677132 / 4194286; 680849 / 4194298 | 655899 / 4194304; 670317 / 4194298 | 692283 / 4194302; 684941 / 4194298 | 667207 / 4194300; 672571 / 4194298 |
| elias_gamma_k0 | 1338682 / 4194286; 1326961 / 4194303 | 1286916 / 4194304; 1288275 / 4194303 | 1367015 / 4194301; 1342801 / 4194303 | 1302708 / 4194300; 1296379 / 4194303 |
| elias_delta_k0 | 0 / 0; 135336 / 2813552 | 0 / 0; 126367 / 2813552 | 0 / 0; 136290 / 2813552 | 0 / 0; 126765 / 2813552 |
| fibonacci_k0 | 648061 / 4194303; 655130 / 4194296 | 632596 / 4194304; 630443 / 4194296 | 654461 / 4194301; 665170 / 4194296 | 635744 / 4194300; 635755 / 4194296 |

524,288-byte window ones counts and Bernoulli null SHA-256:

- 7267: ones `2017628`, null SHA-256 `46594fabb04b3300e0b80e56b6f6422f095bb6de349768c4bd99eaa786930f62`
- 7269: ones `1971968`, null SHA-256 `ddd8485a993ccf75eb6c15c023fab362b16fd5da6a99c66e15eba3fed8860ab8`
- 7801: ones `2035931`, null SHA-256 `0b3446923afe73414aebea42fd7954750128cb4466e7bb7a518b79afc148739a`
- 7803: ones `1981771`, null SHA-256 `1d5ffa6a95b896bc5a61c88994ab7878716fc82cb03c0facc1f4834a490b75d1`

All four 524,288-byte real `elias_delta_k0` parses still complete `0 / 0` words (because the leading 47 zero bits force an initial Elias-delta codeword far longer than the 4,194,304-bit window), and the real-vs-Bernoulli ordering across the other eight families remains consistent with the 131,072-byte and 262,144-byte windows.

Limits: the four q47-prefix files are the complete set of q47-prefix files in the 87-file variable-size CC0 cohort, so the wider 524,288-byte window reuses the same four captures rather than blind captures. As in the original finding, one seeded Bernoulli draw per file/window is descriptive only.

## Reproduce

At `0fb0cdd` (`tools/code_family_screen.py` at `40d1660`, `tools/orf_tokens.py` at `2744ab6`), run the inline reproduction command from `2026-10-27--radialmonster--q47-family-null-reproduction` with `python -I -B` on each of the four verified CC0 files (7267, 7269, 7801, 7803) for window sizes `131072`, `262144`, and `524288` bytes:

    python -I -B - "<FILE>" 131072 <<'PY'
    import hashlib, json, random, sys
    sys.path.insert(0, 'tools')
    import orf_tokens, token_framing_probe as framing, code_family_screen as screen
    nbytes = int(sys.argv[2])
    with open(sys.argv[1], 'rb') as f: data = f.read()
    w, h, payload = orf_tokens.locate_data(data)
    prefix = payload[:nbytes]
    ones = sum(bin(b).count('1') for b in prefix)
    null = framing.bernoulli_bytes(len(prefix), ones/(8*len(prefix)), random.Random(20261021))
    families = [('rice_stop1',5),('rice_stop1',4),('rice_stop1',3),('rice_stop0',5),('exp_golomb',2),('exp_golomb',3),('elias_gamma',0),('elias_delta',0),('fibonacci',0)]
    for name, buf in [('real', prefix), ('bernoulli', null)]:
        bits = bin(int.from_bytes(buf, 'big'))[2:].zfill(len(buf)*8)
        for family, k in families:
            _, (end, count) = screen.count_family(bits, family, k, len(bits))
            print(name, f'{family}_k{k}', count, end)
    print('ones', ones, 'null_sha256', hashlib.sha256(null).hexdigest())
    PY

Repeat with `262144` and `524288` in place of `131072`.
