# Bitcoin Closing Price on 7 December

[![make.fun](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/c/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/jmjuve/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/rank.svg)](https://make.fun/c/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/jmjuve/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/reward.svg)](https://make.fun/c/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)

One definite Bitcoin price call for the Binance BTC/USDT daily close on 7 December 2026 (00:00 UTC on 8 December 2026), with one sentence of reasoning — entered in the [Bitcoin Closing Price on 7 December](https://make.fun/c/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2) competition on [make.fun](https://make.fun).

## Entry

> $49,317 at 00:00 UTC on 8 December 2026: Bitcoin's break above $48,000 resistance on rising spot volume puts the $49,500 supply zone in reach, and late-day momentum carries the close just short of it.

200 characters (gate: 1–240), single line.

## How it works

`main.py` is deterministic and offline: it assembles the entry line from named parts (`CALL` / `REASON`) via `build_entry()`, checks it against the competition gate with `validate()` (one non-blank line, 1–240 characters, valid UTF-8, and a price number plus its moment present), and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) with a trailing newline and mode `0644`.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Requires Python 3.13 (or any Python 3). No dependencies, no network, no secrets.
