# SSL Python Template

A [Copier](https://copier.readthedocs.io/) template for Swarm Systems Lab
Python projects (`uv`, `just`, `ruff`, `pytest`, CI via
[`ssl_ci`](https://github.com/Swarm-Systems-Lab/ssl_ci)), all of it
configurable via copier questions (tests/lint/pre-commit/security/CI/docs
can each be toggled off).

The `project_kind` question selects the project's shape:
- **`package`** (default) - a publishable Python library: docs, Docker,
  PyPI publish workflow available.
- **`simulator`** - a notebook-driven `ssl_simulator` research project
  (notebooks/, output/, controllers/robot_models/visualization scaffolding),
  never published. Use `ssl-pydev new-sim` for a shortcut that sets this for you.
- **`(TODO) C++ pybind package`** - like lieplusplus_py

## Getting Started

### Prerequisites: uv and just

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
curl --proto '=https' --tlsv1.2 -sSf https://just.systems/install.sh | bash -s -- --to ~/.local/bin
```

(Both installers add themselves to `~/.local/bin` - make sure that's on your `PATH`.)

### Generate a New Project

```bash
uv tool install copier
copier copy gh:Swarm-Systems-Lab/ssl_py_template my-new-project
cd my-new-project
just setup
just test
```

Or, for an `ssl_simulator` research project: `uv tool install ssl_pydev` then
`ssl-pydev new-sim my-new-project` (equivalent to `copier copy ... --data
project_kind=simulator`).

Run `just help` in the generated project to see all available commands.

## Template Development

Working on this template itself (not a generated project):

```bash
just setup      # Install template metatesting dependencies
just test       # Run template metatests
just lint       # Lint template code
just security   # Run security scans with semgrep
just typecheck  # Run type checks
just pre-commit # Run pre-commit hooks
just generate   # Generate a test project for manual inspection
```

See [docs/template-development.md](docs/template-development.md) for the
full command reference, architecture notes, and contributing guidelines.

## Documentation

- [Golden Path](docs/golden-path/) - workflows, toolchain, and standards for generated projects
- [Copier Guide](docs/copier.md) - how to use and customize the template

## License

MIT
