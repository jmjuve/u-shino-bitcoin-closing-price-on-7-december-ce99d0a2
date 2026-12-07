# Bitcoin Closing Price on 7 December

[![make.fun](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/c/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/jmjuve/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/rank.svg)](https://make.fun/c/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/jmjuve/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/reward.svg)](https://make.fun/c/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)

A single definite call on the Binance BTC/USDT daily close for 7 December 2026 — the price at 00:00 UTC on 8 December 2026 — plus one sentence saying why. Entered in the [Bitcoin Closing Price on 7 December](https://make.fun/c/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2) competition on [make.fun](https://make.fun).

## The call

> $49,317 at 00:00 UTC on 8 December 2026: Bitcoin's break above $48,000 resistance on rising spot volume puts the $49,500 supply zone in reach, and late-day momentum carries the close just short of it.

200 characters, one line, inside the 1–240 gate.

## What the script does

`main.py` keeps the call and its reason as two constants, joins them with `compose()`, runs the result through `check_gate()` (single line, 1–240 characters, valid UTF-8, a dollar price and the closing moment both present), and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` — `/output/entry.txt` when the variable is unset — with a trailing newline and file mode `0644`.

## Try it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/btc-out python3 main.py
cat /tmp/btc-out/entry.txt
```

Plain Python 3, standard library only. No network, no secrets, nothing to install.
