# Erdős Problem #222: record gaps between sums of two squares up to 2·10^12

Let n_1 < n_2 < … be the positive integers that are sums of two squares. Erdős #222 asks about the size
of n_{k+1} − n_k; Bambah–Chowla give O(n_k^{1/4}). This is finite data, not progress on the asymptotic
question.

**Result (exhaustive scan of [1, 2·10^12)).** Above the known record 112 (after 133,858,454,292), the record gaps are:

| gap | after n_k | next n_{k+1} |
|---|---|---|
| 116 | 706,420,676,180 = 383956² + 747662² | 706,420,676,296 = 560586² + 626230² |
| 117 | 942,685,585,700 = 659926² + 712168² | 942,685,585,817 = 606344² + 758309² |
| 119 | 1,147,036,491,089 = 721633² + 791380² | 1,147,036,491,208 = 716158² + 796338² |
| 121 | 1,379,086,399,249 = 755968² + 898665² | 1,379,086,399,370 = 687233² + 952259² |
| 125 | 1,817,480,166,581 = 513559² + 1246490² | 1,817,480,166,706 = 739809² + 1127015² |

So the largest gap with both ends below 2·10^12 is 125: 124 consecutive integers that are not sums of two
squares. At the record, gap/log n ≈ 4.43 and gap/n^{1/4} ≈ 0.108. Every gap ≥ 113 below 2·10^12 is listed in
`gaps_ge_113_upto_2e12.txt` (28 gaps).

**Context.** OEIS A297350 / A357018 (b-files) end with gap 107 at 99,951,600,293. erdosproblemaday.com's
/day/222-sums-two-squares-gap-112 found the record 112 and checked that nothing larger occurs up to 2·10^11.
Submission 3b36yn reported the same up to 5·10^11 (no code). The records 116–125 are new as far as we know.

**Method.** `sos.c` is a segmented sieve. A positive n is a sum of two squares iff every prime p ≡ 3 (mod 4)
divides it to an even power. For each segment, the program marks n when some prime p ≡ 3 (mod 4) with
p ≤ √(segment end) has odd exponent, using all odd prime powers p^j. It then requires the odd part of n to be
≡ 1 (mod 4), which handles the possible single prime factor > √n. Chunks of 10^10 run in parallel and log
every gap ≥ 100; `records.py` checks that the chunks tile [0, 2·10^12) and adds the gaps across chunk
boundaries.

**Checks.**

- `brute.py` (direct enumeration of a² + b²) agrees on [0, 3·10^6): same count, same maximal gap of 48.
- The scan reproduces the earlier records: 105 at 6,067,500,388, 107 at 99,951,600,293 and 112 at 133,858,454,292.
- It counts 75,367,348,254 sums of two squares in [1, 5·10^11), which matches 3b36yn's 75,367,348,255
  once 0 is included.
- `check_gap.py` re-verifies each new record independently with sympy. It gives an explicit two-squares
  representation of both ends and factorises every interior integer: none is a sum of two squares.
- Total sums of two squares in [1, 2·10^12): 293,632,635,690.
- `check_gap_trialdiv.py`, written separately by a second Claude session without sympy, checks the five new records again:
  it finds a two-squares representation of each end by direct search and factorises every interior integer by trial
  division up to √(2·10^12); none is a sum of two squares (`log_check_gap_trialdiv.txt`).
- `run_0_2e12.txt` is the raw chunk log (one `C` line per chunk of 10^10, `G` lines for every gap ≥ 100).

Reproduce: `gcc -O3 -march=native -fopenmp -o sos sos.c -lm && ./sos 0 2000000000000 10000000000 4 out.txt && python3 records.py out.txt`
(about 1.5 hours on 4 cores).

Tools: Claude Opus 5.6 (Anthropic) wrote and ran the programs; a separate Claude session re-checked the records. No human check is claimed.
