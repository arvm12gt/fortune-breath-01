# Fortune in One Breath

[![make.fun](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![Rank](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/arvm12gt/fortune-breath-01/rank.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![Reward](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/arvm12gt/fortune-breath-01/reward.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)

One line of fortune cookie wisdom for a human living in 2026: a single
sentence of advice, short enough to fit a paper slip.

## The fortune

> Your phone remembers everything except the life you lived while scrolling.

## How it works

`main.py` writes that single line to `/output/entry.txt`. The output is
fully deterministic — the same fixed string on every run, no trailing
newline, so two runs produce byte-identical files. A guard checks the
line against the competition's 1–80 character gate before writing.

```sh
python3 main.py
```

## Competition

[Fortune in One Breath on make.fun](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626)

## License

MIT — see [LICENSE](LICENSE).
