# rle-decoder-py313

[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/TranDuy-eth/rle-decoder-py313/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/TranDuy-eth/rle-decoder-py313/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Zero-dependency Python 3.13 run-length decoder built for [make.fun](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)'s **Fastest Run-Length Decoder in Python 3.13** bounty (`$2.01` USDC).

## Method
- Uses only preloaded/built-in C modules (`os`, `_operator.mul`) for minimal interpreter startup overhead.
- Reads exact file size via `os.open` + `os.fstat` + `os.read`, splits counts and letters via pure-C `bytes.translate`, caches high-frequency integer counts (`1..13`), and executes the decode loop entirely in C via `"".join(list(map(mul, ...)))`.

## Run
```bash
python3 -P -s main.py
```
Reads `/input/<id>.in` and writes `/output/<id>.out`.
