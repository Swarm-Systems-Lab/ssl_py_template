# Template Development

Notes for working on `ssl_py_template` itself - not relevant if you're just generating a project from it (see the root [README](../README.md) for that).

## Repository Structure

```
ssl_py_template/
├── template/              # Template content (copied into generated projects)
│   ├── src/{{ package_name }}/
│   ├── tests/
│   ├── docs/ (optional)
│   ├── .github/workflows/ # Project CI - thin callers into ssl_ci
│   ├── pyproject.toml.jinja
│   └── justfile.jinja
├── tests/                 # Metatests that validate the template itself
├── docs/                  # This documentation site
├── .github/workflows/     # CI for this repo (tests the template, not a generated project)
├── justfile               # Template dev commands (just test, just lint, ...)
├── pyproject.toml         # Metatesting dependencies
└── copier.yml             # Template configuration (questions asked on generation)
```

## Command Reference

```bash
just setup          # Install dependencies with uv
just sync           # Sync all dependency groups
just build           # Build package in development mode

just lint            # Run ruff formatting and linting
just typecheck       # Run type checking with ty (against tests/)
just pre-commit      # Run pre-commit hooks on all files
just security        # Run security scans with semgrep

just test            # Run all metatests with tox (recommended)
just test-fast       # Run metatests in parallel, skip slow tests
just test-one TEST   # Run a specific test by name
just test-multi-py    # Run metatests across Python 3.12-3.14
just list            # List all tox environments

just publish         # Publish with uv (requires UV_PUBLISH_* env vars)
just publish-ci      # Publish with twine (CI-friendly; requires TWINE_* env vars)

just generate        # Generate a test project for manual inspection
just act             # Test this repo's own GitHub Actions workflows locally

just clean           # Clean build and test artifacts
```

## Metatests

`just test` runs `tests/test_template.py`, which generates projects with
`copier copy --defaults` (and per-test `--data` overrides) and checks:

- The expected files exist in the generated output
- The generated project has a usable git repository
- `just setup` + `just test` succeed inside the generated project
- Each `include_*` toggle correctly adds/omits the files it owns
- `project_kind=simulator` adds notebook/research scaffolding, omits
  package-only files, and the result lints/tests clean

Test projects are created under `.test_projects/` (gitignored), and removed
after each run.

## Architecture Notes

**Why a `template/` subdirectory?** Keeps generated-project content separate
from this repo's own metatesting/CI infrastructure - `template/` is what
users get, the root is this repo's own tooling.

**Why `uv` + `pyproject.toml` + `tox`?** Matches what generated projects use,
so contributors only need to know one toolchain. `tox` (via `tox-uv`) gives
isolated, reproducible environments per check (lint/typecheck/tests) without
hand-rolling venv management.

**Why a `project_kind` question instead of a separate template repo?**
Earlier iterations tried a two-repo, two-pass Copier composition
(`ssl_simulator_template` applied on top of this one via a `_tasks` merge
hook). It worked, but every consumer had to pass `--trust`/`--UNSAFE`
permanently, the merge logic needed hand-rolled idempotency, and the two
templates could drift out of sync with each other. `project_kind` reuses the
same `include_*` toggle mechanism already in this file for one more
dimension - no new Copier features, one answers file, one `copier update`.
The tradeoff is a larger `pyproject.toml.jinja`/`justfile.jinja`, which is
an acceptable, bounded cost compared to the composition machinery.

## Contributing

1. Make changes under `template/`
2. `just test` to validate the template still generates a working project
3. `just generate` to inspect a generated project manually if needed
4. `just lint` before committing
