# Troubleshooting

Common issues when working on this project.

## `just` command not found

`just` is the task runner for every recipe below. Install it and make sure `~/.local/bin` is on
your `PATH`:

```bash
curl --proto '=https' --tlsv1.2 -sSf https://just.systems/install.sh | bash -s -- --to ~/.local/bin
```

Run `just --list` to see every available recipe.

## Environment is stale or broken

Symptoms: imports fail, a dependency you just added is missing, or tests behave differently from CI.

```bash
just clean
just setup
```

Note that `uv run` syncs the environment to `pyproject.toml` on every invocation, so it will
**uninstall** packages that are no longer in an active extra. If a dependency keeps disappearing,
check that it is declared in the extra you are syncing.

## Tests pass locally but fail in CI

CI runs the full matrix through `tox`, not bare `pytest`. Reproduce it locally with:

```bash
just test          # what CI runs
just check-all     # lint + security + typecheck + tests
```

## Import errors for this package

The project is installed in editable mode by `just setup`. If imports still fail:

```bash
uv sync
```

Confirm you are running through the project environment (`uv run python ...`) rather than a
system Python.

## Linting or formatting failures

```bash
just lint          # ruff format + check --fix
```

If `pre-commit` blocks a commit, run `just pre-commit` to apply the same checks up front.

## Documentation build fails

```bash
just docs-build      # build the static site
just validate-docs   # sanity-check the built output
just docs            # serve locally at http://localhost:8000
```

A page that exists on disk but is missing from `nav:` in `mkdocs.yml` will not appear in the site;
a page listed in `nav:` that does not exist will fail the build.

## Docs deploy hangs on GitHub Pages

If the deploy job sits at `deployment_queued` until it times out, GitHub Pages has not been enabled
for the repository. Set **Settings -> Pages -> Source** to **GitHub Actions** once, then re-run the
workflow. This is a one-time manual step per repository and cannot be automated from CI.

## Still stuck?

Open an issue including the command you ran, the full traceback, and your OS and Python version.
