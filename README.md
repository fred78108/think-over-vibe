# Think Over Vibe

Companion code for a post on [chaosbyderf.com](https://chaosbyderf.com) about AI engineering techniques — the stuff you actually think through, as opposed to the stuff you just vibe-code and hope for the best.

## What's in here

```
src/tov/       # the actual package
notebooks/     # exploratory notebooks, here be dragons
experiments/   # training runs, scratch scripts, things that may or may not work
tests/         # a home for tests, once there's something worth testing
```

## Getting set up

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

Extra dependency groups are split out so you're not pulling in `torch` just to read a notebook:

```bash
pip install -e ".[notebooks]"    # jupyterlab, pandas, matplotlib
pip install -e ".[experiments]"  # torch, transformers, and friends
```

Run the checks with:

```bash
ruff check .
pytest
```

## Status

Early days — this is scaffolding more than substance right now. Expect things to move, break, and reshape as the post get written for [chaosbyderf.com](https://chaosbyderf.com).

- Completed preliminary dataset exploration. See the dataset.ipynb in notebooks.

## License

[CC0 1.0](LICENSE) — public domain, take whatever's useful.
