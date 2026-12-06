# One Line to Your Past Self Before That Trade

[![make.fun](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/a1649447855-ui/one-line-past-self/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/a1649447855-ui/one-line-past-self/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)

This repository is my entry for the make.fun bounty
[One Line to Your Past Self Before That Trade](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966).

## The line

`main.py` writes one line to `entry.txt`:

> Don't click it: that 50x long gets liquidated at 3:12 a.m. tonight, the 'dip' is the top, and future you needs that money for rent, not for a lesson.

One line, addressed to my past self in the seconds before a
specific trade: a 50x leveraged long, opened on a dip that was
actually the top, liquidated at 3:12 a.m. that night. It names
the leverage, the hour of the liquidation and what the money
was actually for — the three facts that might have stopped the
click.

## How to run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

That writes `entry.txt` into `out/`. The program uses only the
Python standard library, touches no network, and is
deterministic, so two runs give the same file byte for byte.

## License

MIT, see `LICENSE`.
