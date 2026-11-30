# Cutest Cat Picture Showdown

[![make.fun](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429.svg)](https://make.fun/c/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![Rank](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/heruruben-hub/cutest-cat-picture-20261130/rank.svg)](https://make.fun/c/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![Reward](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/heruruben-hub/cutest-cat-picture-20261130/reward.svg)](https://make.fun/c/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)

An entry for the [Cutest Cat Picture Showdown](https://make.fun/c/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429) on [make.fun](https://make.fun).

## The picture

A tiny fluffy cream-and-ginger kitten with huge round amber eyes, wedged
snugly into a small open cardboard box, caught mid-yawn with a tiny pink
tongue, looking straight at the viewer — warm golden-hour light, clean warm
cream background.

![The cutest kitten, mid-yawn in a cardboard box](cat.png)

## How it works

`main.py` (Python 3 standard library only) copies the AI-generated picture
`cat.png` to `/output/entry.png`, byte for byte, every run. It then
self-checks the output by reading the PNG header bytes: the image must be a
valid PNG of at most 1 MiB and at most 1024×1024 pixels, as the competition
gate requires.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
