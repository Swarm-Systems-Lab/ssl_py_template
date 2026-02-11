# SSL Python Template

A modern, opinionated Python project template for the Swarm Systems Lab, built with [Copier](https://copier.readthedocs.io/).

## Overview

This template generates Python projects following the **SSL Golden Path** - a standardized approach emphasizing speed, quality, reproducibility, and developer experience.

## Features

- ⚡ **Fast development** with `uv` for dependency management
- 🎯 **Task automation** with `just` for all common workflows
- 🧪 **Quality assurance** using `ruff`, `pytest`, `mypy`, and `semgrep`
- 📦 **Modern packaging** with `pyproject.toml` and PEP 517/660
- 🚀 **CI/CD ready** with Gitea Workflows (GitHub Actions compatible)
- 📚 **Documentation** with MkDocs Material and mkdocstrings
- 🔒 **Security scanning** with semgrep and gitleaks
- 🐳 **DevContainer support** for consistent dev environments
- 🔄 **Automated updates** with Renovate Bot

## Quick Start

### Creating a New Project

```bash
# Install copier and uv
pip install copier
curl -LsSf https://astral.sh/uv/install.sh | sh

# Generate your project
copier copy gh:SwarmSystemsLab/ssl_py_template my-project
cd my-project

# One-command setup
just setup

# Run tests to verify
just test
```

### Working on Generated Projects

All projects generated from this template use `just` for task automation:

```bash
# Essential commands
just setup          # Initial environment setup
just test           # Run full test suite
just test-fast      # Quick parallel tests
just lint           # Check code style
just typecheck      # Check types
just security       # Run security scans
just check-all      # Full CI simulation
just build          # Build package
```

Run `just --list` in any generated project to see all available commands.

## What You Get

Generated projects include:

- ✅ Modern Python packaging with `src/` layout
- ✅ Fast dependency management with `uv` and `uv.lock`
- ✅ Linting and formatting with `ruff`
- ✅ Testing with `pytest` (coverage, parallel execution)
- ✅ Type checking with `ty` (mypy wrapper)
- ✅ Security scanning with `semgrep`
- ✅ Pre-commit hooks for quality enforcement
- ✅ Task automation with `just` (test, lint, build, docs, etc.)
- ✅ Optional documentation with MkDocs Material
- ✅ Optional examples with Jupyter integration
- ✅ CI/CD workflows for Gitea/GitHub
- ✅ Automated dependency updates with Renovate
- ✅ Secret detection with Gitleaks

## Documentation

- **[Golden Path](golden-path/)** - Development workflows, toolchain, and standards
- **[Copier Guide](copier.md)** - How to use and customize the template

### Golden Path Sections

- **[Prerequisites](golden-path/prereqs.md)** - System requirements and setup
- **[Toolchain](golden-path/toolchain.md)** - Development tools and build process
- **[Structure](golden-path/structure.md)** - Project layout and organization
- **[Tutorials](golden-path/tutorials.md)** - Step-by-step guides
- **[ADRs](golden-path/adrs.md)** - Architecture Decision Records

## Template Development

### For Template Contributors

Working on the template itself:

```bash
# Clone the template repository
git clone https://github.com/SwarmSystemsLab/ssl_py_template
cd ssl_py_template

# Setup template development environment
just setup

# Run template metatests (validates template works)
just test

# Generate a test project for manual inspection
just generate /tmp/test-project

# Test the generated project
cd /tmp/test-project
just setup
just test
```

### Repository Structure

```
ssl_py_template/
├── template/              # Template content (copied to projects)
│   ├── src/{{ package_name }}/
│   ├── tests/
│   ├── docs/
│   ├── .gitea/workflows/ # Project CI workflows
│   ├── pyproject.toml.jinja
│   ├── justfile.jinja
│   └── ...
├── tests/                 # Template metatests
├── docs/                  # Template documentation (this site)
├── .gitea/workflows/      # Template repo CI
├── justfile               # Template dev commands
├── pyproject.toml         # Metatesting dependencies
└── copier.yml             # Template configuration
```

### Available Commands

Template development commands:

```bash
just setup          # Install template dev dependencies
just test           # Run template metatests
just test-fast      # Quick metatests (parallel)
just test-multi-py  # Test on Python 3.10-3.14
just lint           # Lint template code
just generate       # Generate test project
just clean          # Clean test artifacts
just list           # List all tox environments
```

## Philosophy

The SSL Golden Path emphasizes:

1. **Speed**: Fast tools (`uv`, `ruff`, `just`) for rapid iteration
2. **Quality**: Automated linting, testing, type checking, and security scanning
3. **Reproducibility**: Locked dependencies, consistent toolchain, DevContainers
4. **Developer Experience**: One-command setup, clear tasks, comprehensive docs
5. **Automation**: CI/CD, pre-commit hooks, dependency updates
6. **Standards**: PEP 517/660 packaging, src-layout, modern tooling

## Support

- 📚 **Documentation**: [Golden Path Guide](golden-path/)
- 🐛 **Issues**: [GitHub Issues](https://github.com/SwarmSystemsLab/ssl_py_template/issues)
- 💬 **Discussions**: [GitHub Discussions](https://github.com/SwarmSystemsLab/ssl_py_template/discussions)

## License

MIT License - see repository for details.
