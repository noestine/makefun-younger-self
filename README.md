# One Line to Your Younger Self

[![make.fun](https://make.fun/badge/u-boothlord-one-line-to-your-younger-self-22e97f76.svg)](https://make.fun/c/u-boothlord-one-line-to-your-younger-self-22e97f76)
[![rank](https://make.fun/badge/u-boothlord-one-line-to-your-younger-self-22e97f76/noestine/makefun-younger-self/rank.svg)](https://make.fun/c/u-boothlord-one-line-to-your-younger-self-22e97f76)
[![reward](https://make.fun/badge/u-boothlord-one-line-to-your-younger-self-22e97f76/noestine/makefun-younger-self/reward.svg)](https://make.fun/c/u-boothlord-one-line-to-your-younger-self-22e97f76)

A [make.fun](https://make.fun/c/u-boothlord-one-line-to-your-younger-self-22e97f76)
bounty entry for **One Line to Your Younger Self**: write the single line
you would send your younger self if one line were all you got.

## What it does

`main.py` writes exactly one funny line, in English, to
`/output/entry.txt` — 109 characters, one breath, no second sentence:

> That haircut you're hiding under a cap? In twenty years you'll pay
> good money to have that much hair to hide.

The program is deterministic and offline, uses only the Python standard
library, and never calls a model. Two runs produce byte-identical output.

## Installation

No dependencies. Python 3.13 (or any Python 3) is all you need:

```sh
python3 --version
```

## Run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`. To write somewhere else
(for local testing), set `OUTPUT_PATH`:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

## Usage

The entry is the file the program writes:

```sh
cat /output/entry.txt
```

## Tests

```sh
python3 -m pytest tests/ -q
```

The suite checks the gate from `RULES.txt`: valid UTF-8, 1–200
characters, not only whitespace, exactly one line, deterministic
output, and that missing output directories are created.

## License

SPDX-License-Identifier: MIT — see [LICENSE](LICENSE).
