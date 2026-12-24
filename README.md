# Set Cover Blitz

[![make.fun bounty](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![rank](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/sw897636-web/set-cover-blitz-20261224/rank.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![reward](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/sw897636-web/set-cover-blitz-20261224/reward.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)

Exact minimum set cover in pure Python (standard library only), built for the
[make.fun](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
bounty "Set Cover Blitz: Minimum Subsets in Least CPU".

Method: bitmask instances, dominated-set removal, greedy upper bound, and a
decision DFS from the lower bound upward (counting + packing bounds),
branching on the rarest uncovered element with exclusion branching and
candidate-dominance filtering.

Reads the single `.in` file in `$MAKEFUN_INPUT_DIR` (fallback `/input`) and
writes the matching `.out` file in `$MAKEFUN_OUTPUT_DIR` (fallback `/output`):
one line per instance, the fewest subsets covering the universe, or `-1`.
