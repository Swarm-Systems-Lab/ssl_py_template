# Architectural Decision Records (ADRs)

This document records key architectural decisions made during the development of {{ project_name }} and the SSL Golden Path template that generates it.

## What are ADRs?

Architectural Decision Records document important technical choices made during development. They capture:

- **Context**: The situation and forces at play
- **Decision**: What was decided
- **Rationale**: Why this decision was made
- **Consequences**: What results from this decision
- **Alternatives**: What other options were considered

ADRs help new contributors understand why things are the way they are and provide a historical record of technical evolution.

---

## ADR 001: The SSL Golden Path Template

**Date**: 2025-11-15

**Status**: ✅ Accepted

**Context**
Swarm Systems Lab needed a unified approach to Python project development. Each project had different:
- Directory structures and conventions
- Build systems and package managers
- Quality tools and CI/CD pipelines
- Documentation approaches

This inconsistency created:
- **High onboarding friction** for new developers
- **Maintenance burden** from managing different toolchains
- **Quality variance** across projects
- **Knowledge silos** where each project required learning a new setup

**Decision**

Create a comprehensive Copier template ("ssl_py_template") that standardizes:

1. **Project structure** (src/ layout with PEP 517/660)
2. **Toolchain** (uv, just, ruff, hatch-vcs)
3. **Quality gates** (pre-commit, CI/CD, security scanning)
4. **Documentation** (MkDocs with Material theme)
5. **Development environments** (DevContainers, clear prerequisites)

**Rationale**

- **Speed**: New projects from idea to production in minutes, not days
- **Consistency**: All SSL projects follow same patterns
- **Quality**: Automated checks prevent bugs from reaching production
- **Reproducibility**: Identical environments across dev/CI/production
- **Maintainability**: Updates to template can be propagated to all projects

**Consequences**

✅ **Positive**:
- Onboarding time reduced from days to hours
- Code quality improved with automated enforcement
- CI/CD issues drastically reduced
- Cross-project collaboration easier

⚠️ **Negative**:
- Initial learning curve for the toolchain
- Some flexibility lost in favor of standardization
- Must maintain the template itself

**Alternatives Considered**

1. **Cookiecutter templates**: More popular but lacks update mechanism
2. **Manual guidelines**: Too error-prone and inconsistent
3. **Generic templates**: Don't capture SSL-specific needs (C++ bindings, Gitea, etc.)

**Status**: This is the foundation decision for all that follows.

---

## ADR 002: Source Layout (src/)

**Date**: 2025-11-15

**Status**: ✅ Accepted

**Context**

Python projects can use two main layouts:

**Flat layout**: Package in root directory
```
my_package/
    __init__.py
    module.py
tests/
    test_module.py
```

**Src layout**: Package under `src/` directory
```
src/
    my_package/
        __init__.py
        module.py
tests/
    test_module.py
```

**Decision**

Use the **src/ layout** for all projects.

**Rationale**

1. **Test Isolation**: Tests run against installed package, not local files
   - Prevents false positives from accidental imports
   - Catches packaging issues early

2. **Cleaner Imports**: No risk of importing from project root
   - Forces proper package installation
   - Makes import errors explicit

3. **Python Packaging Standards**: Recommended by PyPA and PEP 517/660
   - Better compatibility with build tools
   - Aligns with modern Python packaging

4. **Build Reproducibility**: Ensures tests reflect actual installed behavior
   - What works in tests works for users
   - No "works on my machine" from local imports

**Consequences**

✅ **Benefits**:
- More reliable testing
- Catches packaging bugs early
- Professional project structure

⚠️ **Trade-offs**:
- Requires editable install for development (`pip install -e .`)
- Slightly deeper directory nesting

**Alternatives Considered**:
- **Flat layout**: Simpler but prone to import issues
- **Mixed approach**: Inconsistency would defeat the purpose

---

## ADR 003: Package Manager (uv)

**Date**: 2025-11-16

**Status**: ✅ Accepted

**Context**

Python package management options:
- pip + pip-tools
- Poetry
- Pipenv
- PDM
- uv

**Decision**

Use **uv** as the primary package manager.

**Rationale**

1. **Speed**: 10-100x faster than pip (written in Rust)
   - Install dependencies in seconds vs minutes
   - Critical for CI/CD performance

2. **Compatibility**: Drop-in replacement for pip
   - Uses standard `pyproject.toml`
   - No proprietary lock file formats
   - Easy migration path

3. **Modern Standards**: Supports PEP 735 dependency groups
   ```toml
   [dependency-groups]
   dev = ["pytest", "ruff"]
   docs = ["mkdocs"]
   ```

4. **Integrated venv management**: Creates and manages virtual environments
   - Simplifies setup commands
   - Consistent environment handling

5. **Active Development**: Backed by Astral (creators of Ruff)
   - Rapid improvement and bug fixes
   - Strong community adoption

**Consequences**

✅ **Benefits**:
- Dramatically faster CI/CD pipelines
- Better developer experience (faster installs)
- Modern, well-maintained tool

⚠️ **Trade-offs**:
- Requires installing uv (handled by setup script)
- Team must learn new tool (but similar to pip)

**Alternatives Considered**:

- **pip + pip-tools**: Too slow for modern development
- **Poetry**: Custom lock file format, slower than uv
- **Pipenv**: Less actively maintained, performance issues
- **PDM**: Good but less mature than uv

---

## ADR 004: Task Runner (just)

**Date**: 2025-11-16

**Status**: ✅ Accepted

**Context**

Projects need a way to run common tasks: tests, linting, docs, etc. Options:
- GNU Make
- Python-based scripts
- Shell scripts
- Task runners (just, task, etc.)

**Decision**

Use **just** as the task runner.

**Rationale**

1. **Designed for projects, not building**: Make is for building software; just is for running project tasks

2. **Better Syntax**: Cleaner than Makefiles
   ```bash
   # just
   test:
       uv run pytest

   # vs Makefile
   .PHONY: test
   test:
   	@uv run pytest
   ```

3. **Better Error Messages**: Clear, helpful output

4. **Cross-platform**: Works on Linux, macOS, Windows

5. **Simple**: Easy to learn, minimal concepts

6. **Commands**: Get list with `just --list`

**Consequences**

✅ **Benefits**:
- Self-documenting (`just --list`)
- Easy for contributors to discover commands
- Clean, readable task definitions

⚠️ **Trade-offs**:
- Another tool to install (handled by docs)
- Team familiarity with Make doesn't transfer

**Fallback**: All just recipes call scripts in `scripts/`, so can use those directly

**Alternatives Considered**:
- **Make**: Poor error messages, complex syntax, designed for building
- **Python scripts**: Requires more boilerplate, harder to discover
- **Shell scripts**: No standard way to list available commands

---

## ADR 005: Linting and Formatting (Ruff)

**Date**: 2025-11-16

**Status**: ✅ Accepted

**Context**

Python projects typically need multiple tools:
- Black (formatting)
- isort (import sorting)
- Flake8 (linting)
- pylint (linting)
- pycodestyle (style)

Each has its own configuration, and running all is slow.

**Decision**

Use **Ruff** - an extremely fast Python linter and formatter written in Rust.

**Rationale**

1. **Speed**: 10-100x faster than existing tools
   - Instant feedback on large codebases
   - CI/CD runs in seconds

2. **Unified Tool**: Replaces Black, isort, Flake8, and more
   - Single configuration
   - Consistent behavior
   - Fewer dependencies

3. **Auto-fix**: Can automatically fix violations
   ```bash
   ruff check --fix .
   ```

4. **Compatible**: Designed to replace existing tools
   - Similar configuration to Black/Flake8
   - Drop-in replacement

5. **Modern**: Actively developed by Astral
   - Rapid improvements
   - Strong community

**Consequences**

✅ **Benefits**:
- Dramatically faster linting and formatting
- Simpler tool stack
- Better developer experience

⚠️ **Trade-offs**:
- Some advanced Flake8/pylint plugins not available
- Team must learn Ruff-specific config

**Configuration** in `pyproject.toml`:
```toml
[tool.ruff]
line-length = 100
target-version = "py310"

[tool.ruff.lint]
select = ["E", "F", "W", "I", "UP", "B", "SIM", "RUF"]
```

**Alternatives Considered**:
- **Black + isort + Flake8**: Standard but 10x slower
- **pylint**: Very slow, opinionated
- **autopep8**: Only formatting, no linting

---

## ADR 006: Build Backend (Hatchling + hatch-vcs)

**Date**: 2025-11-17

**Status**: ✅ Accepted

**Context**

Python build backends (PEP 517):
- setuptools
- flit
- poetry-core
- hatchling
- pdm-backend

Projects need version management:
- Manual in `__version__`
- setuptools_scm
- hatch-vcs
- Manual in pyproject.toml

**Decision**

Use **Hatchling** as build backend with **hatch-vcs** for version management.

**Rationale**

1. **Modern Standards**: PEP 517/660 compliant

2. **Version from Git Tags**: Automatic versioning
   ```bash
   git tag v1.0.0
   # Version automatically set to 1.0.0
   ```

3. **Simple Configuration**:
   ```toml
   [build-system]
   requires = ["hatchling", "hatch-vcs"]

   [tool.hatch.version]
   source = "vcs"
   ```

4. **No Version Files**: No need to update `__version__` manually

5. **CI/CD Friendly**: Version driven by tags

**Consequences**

✅ **Benefits**:
- No manual version management
- Single source of truth (git tags)
- Automatic version in builds

⚠️ **Trade-offs**:
- Requires git repository
- Must create tags for versions

**Alternatives Considered**:
- **setuptools + setuptools_scm**: More complex configuration
- **flit**: Doesn't support dynamic versioning as cleanly
- **poetry**: Forces use of Poetry for dependency management

---

## ADR 007: CI/CD Platform (Gitea Workflows)

**Date**: 2025-11-17

**Status**: ✅ Accepted

**Context**

SSL uses self-hosted Gitea for code hosting. Need CI/CD solution that:
- Works with Gitea
- Is familiar to developers
- Can be tested locally

**Decision**

Use **Gitea Workflows** (compatible with GitHub Actions).

**Rationale**

1. **GitHub Actions Compatible**: YAML syntax is identical
   - Knowledge transfers between Gitea and GitHub
   - Can use GitHub Actions documentation
   - Easy to migrate projects

2. **Self-hosted**: Runs on SSL infrastructure
   - No external dependencies
   - Full control over runners
   - Sensitive data stays internal

3. **Standard Format**: Industry-standard workflow syntax
   - Abundant examples and documentation
   - Many pre-built actions available

4. **Local Testing**: Can test with `act`
   ```bash
   act -j test
   ```

**Consequences**

✅ **Benefits**:
- Familiar to anyone who knows GitHub Actions
- Self-hosted means faster, controlled execution
- Easy to migrate to/from GitHub

⚠️ **Trade-offs**:
- Requires Gitea instance with Actions enabled
- Some GitHub Actions may not work (most do)

**Workflows Provided**:
- `.gitea/workflows/ci.yml`: Lint, test, security scans
- `.gitea/workflows/docs.yml`: Build and deploy docs
- `.gitea/workflows/publish.yml`: Publish to PyPI

**Alternatives Considered**:
- **GitLab CI**: Different syntax, harder to migrate
- **Jenkins**: More complex setup, older paradigm
- **GitHub Actions only**: Requires public GitHub or paid plan

---

## ADR 008: Documentation (MkDocs + Material)

**Date**: 2025-11-18

**Status**: ✅ Accepted

**Context**

Documentation tooling options:
- Sphinx (traditional Python docs)
- MkDocs (Markdown-based)
- Docusaurus (React-based)
- Just README

**Decision**

Use **MkDocs** with **Material theme** and **mkdocstrings**.

**Rationale**

1. **Markdown-First**: Write docs in simple Markdown
   - Lower barrier to contribution
   - Easier to maintain than RST

2. **Beautiful by Default**: Material theme is modern and professional
   - Dark/light mode
   - Mobile responsive
   - Search built-in

3. **API Docs from Code**: `mkdocstrings` extracts from docstrings
   ```markdown
   ::: my_package.module
   ```

4. **Fast**: Live reload during development
   ```bash
   just docs
   ```

5. **Hosting Friendly**: Builds static site
   - Deploy anywhere (GitHub Pages, GitLab Pages, S3)
   - No server-side rendering needed

**Consequences**

✅ **Benefits**:
- Beautiful docs with minimal effort
- Documentation in version control
- Easy for non-experts to contribute

⚠️ **Trade-offs**:
- Markdown less powerful than RST (usually not a problem)
- Sphinx ecosystem larger (but MkDocs growing)

**Configuration** in `mkdocs.yml`:
```yaml
theme:
  name: material
plugins:
  - search
  - mkdocstrings:
      handlers:
        python:
          options:
            docstring_style: google
```

**Alternatives Considered**:
- **Sphinx**: More complex, RST learning curve
- **Just README**: Insufficient for larger projects
- **Docusaurus**: Overkill, requires Node.js

---

## ADR 009: Security Scanning (Semgrep)

**Date**: 2025-11-18

**Status**: ✅ Accepted

**Context**

Need to catch security vulnerabilities before production. Options:
- Bandit (Python-specific AST scanner)
- Semgrep (multi-language semantic scanner)
- Snyk (commercial, dependency scanning)
- Manual security reviews

**Decision**

Use **Semgrep** for security scanning.

**Rationale**

1. **Semantic Analysis**: Understands code structure, not just patterns
   - Fewer false positives than regex-based tools
   - Catches complex vulnerabilities

2. **Multi-Language**: Works on Python, JS, etc.
   - Useful if project has multiple languages
   - Consistent tooling

3. **Customizable Rules**: Easy to add custom patterns
   ```yaml
   # Custom rule
   rules:
     - id: no-secrets-in-code
       pattern: password = "..."
   ```

4. **Fast**: Written in OCaml, runs quickly

5. **CI/CD Friendly**: Easy to integrate
   ```bash
   semgrep --config=auto src/
   ```

6. **Free**: Open source with good free tier

**Consequences**

✅ **Benefits**:
- Catches common vulnerabilities automatically
- Runs in CI on every commit
- Educational (teaches secure coding)

⚠️ **Trade-offs**:
- Not a replacement for human security review
- Can have false positives (configure rules)

**Alternatives Considered**:
- **Bandit**: Python-only, less sophisticated
- **Snyk**: Commercial, primarily dependency scanning
- **None**: Unacceptable security risk

---

## ADR 010: Pre-commit Hooks

**Date**: 2025-11-18

**Status**: ✅ Accepted

**Context**

Developers often forget to run linters/formatters before committing. This leads to:
- Failed CI pipelines
- Wasted time fixing trivial issues
- "Fix lint" commits cluttering history

**Decision**

Use **pre-commit** framework with automatic hooks.

**Rationale**

1. **Catch Issues Early**: Before code leaves developer machine
   - Faster feedback
   - No waiting for CI

2. **Automatic**: Runs on `git commit`
   - No forgetting to run checks
   - Consistent enforcement

3. **Fast Subset**: Only essential checks
   - Ruff format/lint
   - Trailing whitespace
   - YAML validation
   (Full checks run in CI)

4. **Configurable**: `.pre-commit-config.yaml`
   ```yaml
   repos:
     - repo: https://github.com/astral-sh/ruff-pre-commit
       hooks:
         - id: ruff
         - id: ruff-format
   ```

5. **Bypassable**: Can skip if needed
   ```bash
   git commit --no-verify
   ```

**Consequences**

✅ **Benefits**:
- Fewer failed CI runs
- Cleaner commit history
- Better code quality

⚠️ **Trade-offs**:
- Slightly slower commits (usually < 1 second)
- Can be bypassed by determined devs

**What Hooks Run**:
- `ruff format`: Auto-format code
- `ruff check --fix`: Auto-fix lint issues
- `trailing-whitespace`: Remove trailing spaces
- `end-of-file-fixer`: Ensure newline at EOF
- `check-yaml`: Validate YAML syntax

**Alternatives Considered**:
- **Manual process**: Too error-prone
- **Git hooks without framework**: Harder to manage
- **Only CI checks**: Slower feedback loop

---

## ADR 011: Type Checking (ty wrapper around mypy)

**Date**: 2025-11-19

**Status**: ✅ Accepted

**Context**

Static type checking options:
- mypy (traditional, PEP 484)
- pyright (Microsoft, fast)
- pyre (Facebook)
- pytype (Google)

**Decision**

Use **ty** (a simpler wrapper around **mypy**) for type checking.

**Rationale**

1. **Industry Standard**: mypy is most widely used
   - Best documentation
   - Most compatible with libraries

2. **Simpler Interface**: ty provides cleaner CLI
   ```bash
   ty check           #Clean simple command
   vs
   mypy --strict --config-file pyproject.toml src/
   ```

3. **Gradual Typing**: Can adopt incrementally
   - Start with loose checking
   - Increase strictness over time

4. **Type Hints Required**: Forces explicit types
   - Better code documentation
   - Catches bugs at development time

**Consequences**

✅ **Benefits**:
- Catches type-related bugs before runtime
- Better IDE autocomplete
- Self-documenting code

⚠️ **Trade-offs**:
- Requires writing type hints (good discipline)
- Some dynamic Python patterns harder to type

**Configuration** in `pyproject.toml`:
```toml
[tool.mypy]
python_version = "3.10"
warn_return_any = true
warn_unused_configs = true
```

**Alternatives Considered**:
- **none**: Too risky for production code
- **pyright**: Faster but less mature ecosystem
- **pyre/pytype**: Less commonly used

---

## Summary of Decisions

| ADR | Decision | Why |
|-----|----------|-----|
| 001 | Golden Path Template | Standardize all SSL Python projects |
| 002 | src/ Layout | Better testing and packaging |
| 003 | uv Package Manager | 10-100x faster than pip |
| 004 | just Task Runner | Clean, simple task definition |
| 005 | Ruff Linter/Formatter | Fast, unified tooling |
| 006 | Hatchling + hatch-vcs | Modern build, automatic versioning |
| 007 | Gitea Workflows | GitHub Actions compatible CI/CD |
| 008 | MkDocs + Material | Beautiful Markdown docs |
| 009 | Semgrep | Semantic security scanning |
| 010 | pre-commit Hooks | Catch issues before commit |
| 011 | ty/mypy | Static type checking |

## Adding Your Own ADRs

As {{ project_name }} evolves, document important decisions here using the template:

```markdown
## ADR XXX: Decision Title

**Date**: YYYY-MM-DD
**Status**: Proposed / Accepted / Deprecated / Superseded

**Context**: What situation led to this decision?

**Decision**: What did you decide?

**Rationale**: Why this decision?

**Consequences**: What are the results?

**Alternatives**: What else was considered?
```

This helps future maintainers understand the evolution of the project.
