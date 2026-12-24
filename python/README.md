# Python project template

Start a Python 3.13+ project with uv, Ruff, ty, and pytest. Install
[uv](https://docs.astral.sh/uv/getting-started/installation/) before you start.

## Start a project

1. Copy the template files into the root of a new repository. Include `.github/`
   and the other dotfiles.
2. Set the project name, description, and author in `pyproject.toml`.
3. Rename `src/python_template/`. Match the project name in lowercase and
   replace hyphens and dots with underscores.
4. Update the imports that use `python_template`. Update the command name and
   its target under `[project.scripts]` in `pyproject.toml`.
5. Run `uv lock`, then `uv sync --locked`. Commit the updated `uv.lock`.
6. Run the checks below.

Before you rename the starter, run `uv run --locked python-template` to see
the greeting. Replace the greeting, command, and tests when you add your
project's first feature.

## Run checks

Run these commands from the root of your new project:

```sh
uv sync --locked
uv run --locked ruff format --check .
uv run --locked ruff check .
uv run --locked ty check
uv run --locked pytest
uv build
```

GitHub Actions runs the same checks on pushes and pull requests. Pytest fails
if total measured coverage under `src/` drops below 90%.
