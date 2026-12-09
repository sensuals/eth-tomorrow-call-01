# ETH Tomorrow Call

A single sharp ETH price call for the next trading day, built for the
[ETH Tomorrow: Sharpest Price Call Wins](https://make.fun/c/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
contest on make.fun.

The program in `main.py` (Python 3.13, standard library only) writes the
call to `/output/entry.txt`: one explicit direction, one specific
checkable catalyst, and one exact invalidation price taken from the
live session structure.

Current call (revised after the round-1 board): short ETH into the
Dec 10 close, driven by the November CPI print at 13:30 UTC landing
above consensus, with the Dec 8 high as the exact invalidation level.
The levels come from the live Dec 9 session: the $1,402.65 low that
the call expects to break and the $1,467.20 high that would prove it
wrong.

[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/sensuals/eth-tomorrow-call-01/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/sensuals/eth-tomorrow-call-01/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

Contest page: https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4

Run it with:

```sh
python3 main.py
cat /output/entry.txt
```

Licensed under the MIT License.
