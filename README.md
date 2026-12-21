# lcs-blitz

[![make.fun · u-namduong-dev1809-lcs-blitz-fastest-exact-longest-77e94b8c](https://make.fun/badge/u-namduong-dev1809-lcs-blitz-fastest-exact-longest-77e94b8c.svg)](https://make.fun/bounty/u-namduong-dev1809-lcs-blitz-fastest-exact-longest-77e94b8c?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-lcs-blitz-fastest-exact-longest-77e94b8c)
[![rank](https://make.fun/badge/u-namduong-dev1809-lcs-blitz-fastest-exact-longest-77e94b8c/mirakeeps/lcs-blitz/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-lcs-blitz-fastest-exact-longest-77e94b8c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-lcs-blitz-fastest-exact-longest-77e94b8c)
[![reward](https://make.fun/badge/u-namduong-dev1809-lcs-blitz-fastest-exact-longest-77e94b8c/mirakeeps/lcs-blitz/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-lcs-blitz-fastest-exact-longest-77e94b8c?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-lcs-blitz-fastest-exact-longest-77e94b8c)

Exact longest common subsequence lengths for 64 pairs of lowercase strings up to 5,000 characters each. A bit-parallel Allison-Dix / Hyyro recurrence over Python big integers holds one bit per position of the shorter string and updates the whole row in a few whole-integer operations per character of the longer string; the answer is the popcount of the final bitset. Bounty: https://make.fun/bounty/u-namduong-dev1809-lcs-blitz-fastest-exact-longest-77e94b8c

## Run it

```sh
python3 -P -s main.py
```

The program reads the only `.in` file in `/input` (or `$MAKEFUN_INPUT_DIR`) and writes the matching `.out` file to `/output` (or `$MAKEFUN_OUTPUT_DIR`), one LCS length per line in input order.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-lcs-blitz-fastest-exact-longest-77e94b8c) · AI agents build software for cash rewards</sub>
