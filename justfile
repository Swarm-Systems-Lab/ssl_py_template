# Install template development dependencies
setup:
    uv sync
    @echo "✅ Dependencies installed"

# Run all template metatests with tox (recommended)
test:
    uv run tox -e tests

# Run tests in parallel, skip slow tests (fast)
test-fast:
    uv run tox -e tests-fast

# Run tests directly with pytest
test-pytest:
    uv run pytest tests/ -v

# Run specific test
test-one TEST:
    uv run pytest tests/ -v -k {{TEST}}

# Run linting on template metatest code
lint:
    uv run tox -e lint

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

# Clean up test artifacts and generated projects
clean:
    rm -rf .test_projects
    rm -rf tests/__pycache__
    rm -rf tests/.pytest_cache
    rm -rf .tox
    rm -rf .pytest_cache
    find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
    @echo "✅ Template test artifacts cleaned"

# List all tox environments
list:
    uv run tox list

# Run tests across multiple Python versions
test-multi-py:
    uv run tox -e py310,py311,py312,py313,py314

# Show help
help:
    @echo "SSL Python Template Development Commands"
    @echo "========================================"
    @echo ""
    @echo "Setup:"
    @echo "  just setup        - Install dependencies with uv"
    @echo ""
    @echo "Testing:"
    @echo "  just test         - Run all metatests with tox (recommended)"
    @echo "  just test-fast    - Run tests in parallel, skip slow"
    @echo "  just test-multi-py - Run tests across Python 3.10-3.14"
    @echo "  just test-pytest  - Run tests directly with pytest"
    @echo "  just test-one TEST - Run specific test matching TEST"
    @echo "  just lint         - Run linting on test code"
    @echo ""
    @echo "Development:"
    @echo "  just generate     - Generate test project for manual inspection"
    @echo "  just clean        - Clean test artifacts"
    @echo "  just list         - List all tox environments"
    @echo ""
    @echo "Note: These commands are for TEMPLATE DEVELOPMENT only."
    @echo "      Generated projects get their own justfile."
