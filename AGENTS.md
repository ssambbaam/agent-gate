# Agent instructions

- After editing Python files, run `uv run ruff check --fix` and `uv run ruff format`.
- Before finishing, `uv run ruff check` and `uv run ruff format --check` must pass.
- Do not silence rules with `# noqa` or by changing the Ruff configuration.
- Write files with the file edit tool, not with shell commands.
