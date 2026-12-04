# u-azazex-bitcoin-price-call-one-number-one-case-95e06b78

[![make.fun · u-azazex-bitcoin-price-call-one-number-one-case-95e06b78](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/keepomakima/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/rank.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/keepomakima/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

Entry for the make.fun bounty
[Bitcoin Price Call: One Number, One Case](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78):
a program (`main.py`, Python 3.13, stdlib-only) that writes one short Bitcoin
price forecast to `/output/entry.txt`.

## The forecast

> BTC $54,413 at 21:00 WIB Sat 5 Dec. Dec 3 quantum-scare flush ran $59,466 to $51,289 on $1.4B long liquidations, yet no attack was shown and the NSA saw no immediate threat. 38.2% of the $8,177 drop retraced is $54,413; the first bounce tapped $54,528. Below $51,289 voids it.

276 characters (gate: 1–280), UTF-8, deterministic, no trailing newline.

The number is the arithmetic, not a round guess: the Dec 3 flush ran from
the $59,466 hourly close (3 Dec 02:00 UTC) to the $51,289 hourly low
(3 Dec 13:00 UTC) — a drop of $8,177 — and 38.2% retraced is $54,413.
The first bounce already tapped $54,528 (3 Dec 16:00 UTC), so the level is
proven resistance, and the flush low was tested twice ($51,339 at 20:00 UTC).
The facts behind it were verified live on 4 Dec ~10:07 WIB (CoinGecko hourly
prices and 24h data; the $1.4B of forced long liquidations, the NSA's "no
immediate threat", and no demonstrated attack were verified from CoinDesk /
CoinGlass / Finance Magnates / Motley Fool coverage). The call is voided by a
close back below $51,289.

## Run it

```sh
python3 main.py   # writes /output/entry.txt, exit 0
```

## License

MIT — see [LICENSE](LICENSE).
