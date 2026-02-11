# Toolchain & Build

## Development Environment Setup

### Prerequisites

- **Python 3.10+** (3.11+ recommended)
- **uv** - Modern Python package manager
- **just** - Task runner
- **Git** - Version control

### Quick Setup

```bash
# Clone the repository
git clone <your-repo-url>
cd <your-project>

# One-command setup (installs uv/just if needed)
just setup

# Verify everything works
just test
```

The `just setup` command:
1. Installs `uv` if not available
2. Installs `just` if not available
3. Locks dependencies with `uv lock`
4. Creates `.venv` virtual environment
5. Installs all development dependencies
6. Installs package in editable mode
7. Sets up pre-commit hooks

### Manual Setup (without just)

If you prefer manual setup:

```bash
# Install uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install just
curl --proto '=https' --tlsv1.2 -sSf https://just.systems/install.sh | bash -s -- --to ~/.local/bin

# Lock dependencies and setup environment
uv lock
./scripts/ci/setup-env.sh --extras dev,lint,tests,type-checking,pre-commit

# Activate environment
source .venv/bin/activate
```

## Build Process

{{ project_name }} uses a hybrid build system:

- **Python Side**: scikit-build-core manages the wheel building
- **C++ Side**: CMake configures the pybind11 extension module

### Building for Development

```bash
uv run pip install -e .
```

This compiles the C++ extension and installs the package in editable mode.

### Building Distribution

```bash
uv build
```

Creates source and wheel distributions in `dist/`.

### Key Dependencies

- **Eigen3**: Linear algebra library (fetched automatically if not system-installed)
- **Lie++**: Core Lie group algorithms (fetched from GitHub)
- **pybind11**: Python/C++ binding generator

### Eigen3: system vs CMake-fetched

The CMake configuration will attempt to use a system-installed Eigen3 (e.g., `libeigen3-dev` on Debian). If Eigen is not available, CMake's `FetchContent` will download a pinned Eigen release. To force using the system Eigen, install `libeigen3-dev` before building.

### Build variants (Debug / Release)

To build with debug symbols (useful for native debugging):

```bash
CMAKE_BUILD_TYPE=Debug uv run pip install -e .
```

For optimized release builds:

```bash
CMAKE_BUILD_TYPE=Release uv run pip install -e .
```

If using `ninja`, prefer setting `CMAKE_GENERATOR`:

```bash
export CMAKE_GENERATOR=Ninja
uv run pip install -e .
```

## Quality Assurance

All quality checks are accessible via `just` commands:

### Linting and Formatting

```bash
just lint          # Run ruff check + format check

# Or directly with uv
uv run ruff check .          # Check for issues
uv run ruff check --fix .    # Auto-fix issues
uv run ruff format .         # Format code
```

### Testing

```bash
just test          # Full test suite with coverage
just test-fast     # Parallel tests, skip slow tests
just test-one NAME # Run specific test
just test-multi-py # Test on Python 3.10-3.14

# Or directly with uv/pytest
uv run pytest                    # All tests
uv run pytest -n auto            # Parallel
uv run pytest --lf               # Re-run last failures
uv run pytest --pdb              # Debug on failure
uv run pytest -k test_name       # Run specific test
```

### Type Checking

```bash
just typecheck     # Run ty/mypy type checking

# Or directly
uv run ty check
```

### Security Scanning

```bash
just security      # Run semgrep security scans

# Or directly
uv run semgrep --config=auto src/
```

### Pre-commit Hooks

```bash
just pre-commit    # Run all pre-commit hooks manually

# Hooks run automatically on git commit
# To bypass (not recommended): git commit --no-verify
```

### Full CI Simulation

```bash
just check-all     # Run lint, security, test, typecheck, pre-commit
                   # This is what CI runs - do this before pushing!
```

### Documentation (when enabled)

```bash
just docs          # Start doc server at http://localhost:8000
just docs-build    # Build static docs
just validate-docs # Validate documentation structure

# Or directly
uv run mkdocs serve       # Dev server
uv run mkdocs build       # Static build
```

## CI/CD

The project uses Gitea Workflows (GitHub Actions compatible) for automated testing and publishing.

### Workflows

- **CI** (`.gitea/workflows/ci.yml`): Runs on every push
  - Tests with `just test`
  - Linting with `just lint`
  - Security scans with `just security`
  - Type checking with `just typecheck`
  - Pre-commit hooks with `just pre-commit`

- **Docs** (`.gitea/workflows/docs.yml`): Builds/deploys docs on version tags
  - Builds with `just docs-build`

- **Publish** (`.gitea/workflows/publish.yml`): Publishes to PyPI on version tags
  - Builds with `just build`
  - Publishes with `just publish-ci`

### Local CI Simulation

```bash
# Full check (what CI runs)
just check-all

# Test workflows locally with act (requires Docker)
just act
```
