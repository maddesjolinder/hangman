# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project state

This is a freshly scaffolded `uv` project (Python >= 3.12). It currently contains only a stub `main.py` and has no dependencies, tests, or implemented game logic yet. The intended purpose is a hangman game.

## Tooling

The project uses [uv](https://docs.astral.sh/uv/) for environment and dependency management (`pyproject.toml` + `.python-version` pinned to 3.12, `uv.lock` once dependencies are added).

## Commands

```bash
uv run main.py          # run the program
uv add <package>        # add a runtime dependency (updates pyproject.toml + lockfile)
uv add --dev <package>  # add a dev dependency
uv sync                 # sync the venv to match pyproject.toml / lockfile
```

There is no test runner, linter, or formatter configured yet. If tests are added with pytest, run them via `uv run pytest` (single test: `uv run pytest path/to/test.py::test_name`).
