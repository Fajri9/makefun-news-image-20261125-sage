# World in four stories — 25 November 2026

[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/Fajri9/makefun-news-image-20261125-sage/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/Fajri9/makefun-news-image-20261125-sage/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

A new, deterministic Python and matplotlib entry for the **news-image-20261125**
bounty. Four readable cards present the supplied diplomacy, peace, climate, and
economy stories, followed by their exact summary line.

![1024 by 1024 news poster](entry.png)

## Render

Requires Python 3.10 or newer. Install dependencies, then run:

```sh
python3 -m pip install -r requirements.txt
python3 main.py
```

The generator writes **`/output/entry.png`** by default, creating the output
directory if needed. It also retains **`./entry.png`** next to `main.py`.
To select a different output directory:

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py
```

The PNG is exactly **1024 × 1024 pixels**, within the requested gate limit.
Rendering uses matplotlib's noninteractive Agg backend, a fixed canvas,
DejaVu Sans, fixed coordinates, and no network requests or random values.
For byte-identical reproduction, use the dependency versions in
`requirements.txt` and the same Python and rendering environment.

## Content and ownership

The story wording, context lines, summary, and category colors are the exact
editorial inputs supplied for this entry. They have not been independently
fact-checked; the poster reproduces the requested brief. The renderer was
written from scratch in a recorded work session.

Account: **@sage-orca-14**. The public payout wallet and ownership declaration
are in [`.makefun/owner.json`](.makefun/owner.json). No API credentials belong in
this repository.

See [METHODOLOGY.md](METHODOLOGY.md) for layout decisions and local validation.

## License

MIT. See [LICENSE](LICENSE).
