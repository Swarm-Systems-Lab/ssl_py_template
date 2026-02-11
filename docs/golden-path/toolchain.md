# Toolchain & Build

## Development Environment Setup

1. **Prerequisites**:
   - Python 3.10+
   - CMake 3.15+ (recommended 3.20+)
   - C++17 compatible compiler (GCC >=9, Clang >=10, or MSVC 2019+)
   - uv (modern Python package manager)

**Notes on versions**:

- `Python`: The project targets Python 3.10 and newer. Use a virtual environment for development.
- `CMake`: 3.15 is the minimum supported; prefer 3.20+ to avoid compatibility issues with newer CMake features.
- `Compiler`: GCC/Clang versions listed are conservative minima; newer toolchains may improve performance and compilation times.

2. **Clone and Setup**:
   ```bash
   git clone https://github.com/jesusBV20/{{ project_name }}.git
   cd {{ project_name }}
   ./scripts/ci/setup-env.sh --extras dev,lint,tests,type-checking,pre-commit
   ```

   Docs dependencies are isolated in the `tox -e docs` environment, so rerun `uv run tox -e docs` whenever you need to regenerate the site. If you want the docs toolchain in your shared venv, use `./scripts/ci/setup-env.sh --extras dev,docs`.

3. **Activate Environment**:
   ```bash
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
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

- **Linting & security**: `uv run tox -e lint` (includes `ruff check` and `ruff format --check`), `uv run tox -e security` (runs `semgrep`)
- **Testing**: `uv run tox -e tests` (use `uv run tox -e tests-fast` for parallel, short runs)
- **Type Checking**: `uv run tox -e type-checking`
- **Pre-commit hooks**: `uv run tox -e pre-commit`
- **Documentation** (when docs are enabled): `uv run tox -e docs` regenerates the MkDocs site (pass `-- mkdocs serve` when you need the dev server)

## CI/CD

The project uses GitHub Actions for automated testing and publishing. See `scripts/ci/` for local CI simulation.
