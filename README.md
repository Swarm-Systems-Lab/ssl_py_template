# SSL Python Template

A [Copier](https://copier.readthedocs.io/) template for creating publishable
Python libraries following Swarm Systems Lab development standards (`uv`,
`just`, `ruff`, `pytest`, CI via [`ssl_ci`](https://github.com/Swarm-Systems-Lab/ssl_ci)).

For research/experiment projects that *consume* a library like `ssl_simulator`
rather than publish one, see
[`ssl_simulator_template`](https://github.com/Swarm-Systems-Lab/ssl_simulator_template) instead.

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
