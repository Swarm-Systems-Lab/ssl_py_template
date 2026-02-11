# Project Structure

This template follows the modern `src` layout and provides a clear separation between source code, tests, and maintenance scripts.

## Directory Layout

```text
.
├── copier.yml             # Template configuration
├── justfile               # Entry point for developer tasks
├── LICENSE                # Project license (configurable)
├── mkdocs.yml             # Documentation configuration
├── pyproject.toml         # Build system and tool settings
├── README.md              # Project overview
├── docs/                  # Markdown documentation files
│   ├── golden-path.md     # The Golden Path guide
│   └── usage.md           # Usage and development examples
├── scripts/               # Shared logic for tasks and CI
│   ├── ci/                # Scripts for quality gates (lint, test, security)
│   ├── docs/              # Documentation automation
│   └── release/           # Build and publication scripts
├── src/
│   └── {{ package_name }}/# Main package source code
│       └── __init__.py
├── tests/                 # Test suite (mirrors src structure)
│   └── test_basic.py
└── .gitea/workflows/      # CI/CD pipelines (compatible with GitHub Actions)
```

## Key Components

### `src/` Layout
We use the `src/` layout (PEP 517) to ensure:
- Tests run against the installed package, not local files.
- No accidental imports of files in the project root.
- Clear distinction between metadata and executable code.

### `justfile`
The `justfile` is the primary interface for developers. Instead of remembering complex commands or script locations, you use `just <command>`. Key commands:
- `just setup`: Initialize the development environment.
- `just check-all`: Run all quality checks (lint, type, test).
- `just docs`: Hot-reloading documentation preview.

### `scripts/`
Logic that is too complex for a `justfile` or needs to be reused in CI is stored in `scripts/`. These are modular, POSIX-compliant shell scripts that can be run independently on Linux systems.

### `docs/`
Documentation is treated as code. Markdown files are stored here and served via MkDocs using the Material theme. API documentation is automatically extracted from Python docstrings using `mkdocstrings`.
