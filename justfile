# ============================================================================
# Setup & Environment
# ============================================================================

# Setup the development environment (dev deps only by default)
setup:
    uv lock
    bash shared/ci/setup-env.sh --extras dev,lint,tests,type-checking,pre-commit

# Sync all dependency groups
sync:
    uv sync --frozen --all-extras

# Build and install the package in development mode
build:
    uv build

# ============================================================================
# Development & Code Quality
# ============================================================================

# Run linting and formatting checks
lint:
    uv run ruff format .
    uv run ruff check . --fix

# Run type checking
typecheck:
    uv run ty check src/ssl_pydev

# Run pre-commit hooks on all files
pre-commit:
    uv run pre-commit run --all-files --show-diff-on-failure

# Run security scans with semgrep
security:
    uv run semgrep --config p/ci --config .semgrep.yml

# ============================================================================
# Testing
# ============================================================================

# Run all tests with tox (recommended)
test:
    uv run tox -e tests

# Run tests in parallel, skip slow tests
test-fast:
    uv run tox -e tests-fast

# Run specific test by name
test-one TEST:
    uv run pytest tests/ -v -k "{{TEST}}"

# Run tests across multiple Python versions
test-multi-py:
    uv run tox -e py312,py313,py314

# List all available tox environments
list:
    uv run tox list

# ============================================================================
# Publishing
# ============================================================================

# Publish artifacts with uv (requires UV_PUBLISH_* env vars)
publish:
    bash shared/publish/publish.sh

# Publish artifacts with twine (CI-friendly; requires TWINE_* env vars)
publish-ci:
    bash shared/publish/publish_ci.sh

# ============================================================================
# Project Generation & CI Testing
# ============================================================================

# Generate a test project locally for manual inspection
generate OUTPUT="./.test_projects/just_project":
    uv run copier copy --vcs-ref=HEAD --defaults . {{OUTPUT}}
    git -C {{OUTPUT}} init
    git -C {{OUTPUT}} add .
    git -C {{OUTPUT}} commit -m "Initial commit"
    @echo "✅ Test project generated at: {{OUTPUT}}"
    @echo ""
    @echo "To test it:"
    @echo "  cd {{OUTPUT}}"
    @echo "  just setup"
    @echo "  just test"

# Test CI workflows locally with act
act:
    bash shared/ci/test_workflows.sh

# ============================================================================
# Utilities
# ============================================================================

# Clean all build and test artifacts
clean:
    rm -rf build dist .pytest_cache .ruff_cache .venv site cov.xml .coverage .tox .mypy_cacho .test_projects
    rm -rf tests/.pytest_cache
    find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true

# Show help information
help:
    @echo "SSL Python Template Development Commands"
    @echo "========================================"
    @echo ""
    @echo "Setup & Environment:"
    @echo "  just setup        - Install dependencies with uv"
    @echo "  just sync         - Sync all dependency groups"
    @echo "  just build        - Build package in development mode"
    @echo ""
    @echo "Development & Code Quality:"
    @echo "  just lint         - Run ruff formatting and linting"
    @echo "  just typecheck    - Run type checking with ty"
    @echo "  just pre-commit   - Run pre-commit hooks on all files"
    @echo "  just security     - Run security scans with semgrep"
    @echo ""
    @echo "Testing:"
    @echo "  just test         - Run all tests with tox (recommended)"
    @echo "  just test-fast    - Run tests in parallel, skip slow tests"
    @echo "  just test-one TEST - Run specific test by name"
    @echo "  just test-multi-py - Run tests across Python 3.12-3.14"
    @echo "  just list         - List all tox environments"
    @echo ""
    @echo "Publishing:"
    @echo "  just publish      - Publish with uv"
    @echo "  just publish-ci   - Publish with twine (CI-friendly)"
    @echo ""
    @echo "Project Generation & CI:"
    @echo "  just generate     - Generate test project for manual inspection"
    @echo "  just act          - Test CI workflows locally"
    @echo ""
    @echo "Utilities:"
    @echo "  just clean        - Clean build and test artifacts"
    @echo "  just help         - Show this help message"
    @echo ""
    @echo "Note: These commands are for TEMPLATE DEVELOPMENT only."
    @echo "      Generated projects get their own justfile."
