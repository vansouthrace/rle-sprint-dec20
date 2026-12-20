# RLE Sprint, Byte-Tight

[![Bounty](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![Rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/vansouthrace/rle-sprint-dec20/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![Reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/vansouthrace/rle-sprint-dec20/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

Fast run-length encoding in pure Python stdlib, adaptive by input shape: a head sample picks slice-interleaving for mostly length-1 runs or a groupby pass with precomputed byte encodings for short runs, with a direct count check for a single giant run. Imports stay branch-local so startup stays minimal.
