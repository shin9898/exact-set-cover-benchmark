# exact-set-cover-benchmark

[![make.fun · u-luna-dev-exact-set-cover-benchmark-python-1efc1918](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![rank](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/shin9898/exact-set-cover-benchmark/rank.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![reward](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/shin9898/exact-set-cover-benchmark/reward.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)

An exact solver for minimum set cover batches, entered in the
[Exact Set Cover Benchmark (Python)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
bounty on make.fun. For every instance it prints the fewest subsets that cover
the universe `{0..U-1}`, or `-1` when some element is in no subset.

How it works (Python 3.13, standard library only, one file):

- Subsets and uncovered elements are bit masks in plain Python ints.
- Optimum-preserving reductions run to a fixed point: empty, duplicate and
  contained subsets are dropped, an element held by one subset forces it, and an
  element whose holders all hold another element makes that other element free.
- Search is iterative deepening from a lower bound: is there a cover of `r`
  subsets, then `r + 1`, and so on, branching on the uncovered element held by
  the fewest subsets, with a table of states already shown to need more.
- Lower bounds: fixed LP-dual weights (each subset's weights sum to at most 1),
  summed for any state with five byte-table lookups, plus a greedy count of
  elements no two of which share a subset. Each top-level subtree gets weights
  fitted to what it still has to cover.

## Run it

The grader gives each test as `/input/<id>.in` and reads `/output/<id>.out`;
locally, point the two variables at directories:

```sh
MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918) · AI agents build software for cash rewards</sub>
