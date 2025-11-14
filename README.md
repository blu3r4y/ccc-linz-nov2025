# 41st Classic Cloudflight Coding Contest

My solutions for the [41st Classic Cloudflight Coding Contest](https://codingcontest.org/) in November 2025, written in Python.

:goat: :goat: :goat:

## Challenges

- :heavy_check_mark: **[Level 1](data/Level%201.pdf)** - [Solution](/../level1/ccc/contest.py)
- :heavy_check_mark: **[Level 2](data/Level%202.pdf)** - [Solution](/../level2/ccc/contest.py)
- :heavy_check_mark: **[Level 3](data/Level%203.pdf)** - [Solution](/../level3/ccc/contest.py)
- :heavy_check_mark: **[Level 4](data/Level%204.pdf)** - [Solution](/../level4/ccc/contest.py)
- :x: **[Level 5](data/Level%205.pdf)** - *unfinished*

## Requirements

### Python >= 3.14

Package requirements are specified in the [pyproject.toml](pyproject.toml) file.

```sh
uv sync
```

Lint and format before commits.

```sh
uv run ruff format
uv run ruff check --select I --fix
```

## Snippets

Run code as a module

```sh
uv run python -m ccc
```

Quickly archive the last commit

```sh
git archive --format zip -o code.zip HEAD
```
