# 🎯 SSL Python Template

[![Template Metatests](https://img.shields.io/badge/tests-passing-brightgreen)](https://github.com/SwarmSystemsLab/ssl_py_template)

⚠️ **Warning:** This project is a work in progress and uses Generative AI for both documentation and code generation.

A [Copier](https://copier.readthedocs.io/) template for creating Python projects following SSL (Swarm Systems Lab) development standards.

## 📦 For Users: Creating a New Project

```bash
# Install copier and uv
pip install copier
curl -LsSf https://astral.sh/uv/install.sh | sh

# Generate your project
copier copy gh:SwarmSystemsLab/ssl_py_template my-new-project
cd my-new-project

# Start developing
uv sync --group dev
uv run tox -e tests

For linting, use `uv run tox -e lint` (this runs `ruff check` and `ruff format --check`), and `uv run tox -e security` for security scans with semgrep. When documentation is installed, run `uv run tox -e docs` to rebuild the MkDocs site.
```

**What you get:**
- ✅ Modern Python packaging (`pyproject.toml`, PEP 735)
- ✅ Fast dependency management (`uv`)
- ✅ Linting & formatting (`ruff`)
- ✅ Testing (`pytest`)
- ✅ Task automation (`just`)
- ✅ Pre-commit hooks
- ✅ Optional documentation (`mkdocs`)
- ✅ CI/CD workflows (.gitea/GitHub Actions)

---

## 🛠️ For Developers: Working on This Template

### Repository Structure

```
ssl_py_template/
├── template/                  # Template content (copied to projects)
│   ├── src/{{ package_name }}
│   ├── tests/
│   ├── docs/ (optional)
│   ├── .gitea/workflows/      # Project CI workflows
│   ├── pyproject.toml.jinja
│   ├── justfile.jinja
│   ├── renovate.json          # Dependency updates
│   ├── .gitleaks.toml         # Secret detection
│   └── ...
│
├── tests/                     # Template metatests (validates template)
│   ├── conftest.py
│   ├── test_template.py
│   └── test_gitleaks.py
│
├── docs/                      # Template documentation
│   ├── decisions/             # Architecture Decision Records (ADRs)
│   ├── ARCHITECTURE.md        # Architecture documentation
│   └── ISOLATION_DESIGN.md    # Isolation design principles
│
├── .gitea/workflows/          # Template repo CI
│   └── template-metatests.yml # Tests THIS repo
│
├── justfile                   # Template dev commands (just test, just lint, etc.)
├── pyproject.toml             # Metatesting dependencies (uv + tox)
├── copier.yml                 # Template configuration
├── renovate.json              # Dependency automation
└── README.md                  # This file
```

**Key Design:**
- `template/` contains everything copied to generated projects
- `tests/` contains metatests that validate the template works correctly
- `docs/` contains template repository documentation
- Root contains repo infrastructure (CI, justfile, tox config)
- Uses `uv` with `pyproject.toml` + `tox` (modern, fast, standardized)

### Quick Start

```bash
# 1. Install dependencies with uv
uv sync

# 2. Run metatests with tox (recommended)
uv run tox -e tests

# Or run metatests directly with pytest
uv run pytest tests/ -v

# Run tests in parallel (fast, skip slow tests)
uv run tox -e tests-fast

# 3. Run linting
uv run tox -e lint

# 4. Generate a test project for manual inspection
uv run copier copy --vcs-ref=HEAD . /tmp/test-project

# 5. See all available commands
just help

# Or see all tox commands
uv run tox list
```

### Development Workflow

1. **Make changes** to template files in `template/`
2. **Test changes**: `uv run tox -e tests` or `uv run pytest tests/`
3. **Manual testing**: `uv run copier copy --vcs-ref=HEAD . /tmp/test-proj`
4. **Verify**: `cd /tmp/test-proj && uv sync && pytest`
5. **Commit** when tests pass

### Metatesting

**What are metatests?** Tests that validate the template itself:
- ✅ Template generates valid projects
- ✅ Generated Python files are syntactically correct
- ✅ Generated projects install and pass tests
- ✅ Generated projects pass linting
- ✅ Generated projects can be built into distributable packages
- ✅ Optional features (docs, examples, docker) work correctly
- ✅ No template markers ({{, {%) remain in generated files
- ✅ Secret detection (gitleaks) works as expected

**Where test projects go:** `.test_projects/` at repository root
- Created during test runs
- Automatically cleaned up (only failures kept for debugging)
- Ignored by git

**Running tests:**
```bash
# All tests (using tox - recommended)
uv run tox -e tests

# Fast tests (parallel, skip slow)
uv run tox -e tests-fast

# All tests (using pytest directly)
uv run pytest tests/ -v

# Specific test file
uv run pytest tests/test_template.py -v

# Specific test
uv run pytest tests/test_template.py::test_template_with_defaults -v
uv run pytest .template/tests/ -v

# Specific test
uv run pytest .template/tests/ -k "test_generates_valid"

# Parallel (faster)
uv run pytest .template/tests/ -n auto

# Keep all test projects (for debugging)
uv run pytest .template/tests/ --tmp-path-retention-policy=all
```

See [`.template/tests/README.md`](.template/tests/README.md) for details.

---

## 🏗️ Architecture Decisions

### Why `template/` subdirectory?

**Clarity**: Separates template content from repo infrastructure
- `template/` = what users get
- `.template/` = development tools
- Root = repo metadata

**Clean workflows**: `.gitea/workflows/template-metatests.yml` tests THE TEMPLATE, not generated projects

### Why `uv` + `pyproject.toml`?

**Modern**: PEP 735 dependency groups, faster than pip, native lockfiles

**Consistent**: Template uses `uv`, so metatesting uses `uv`

**Simple**: One tool, one config file

### Why simplified tests?

**Focused**: Test what matters - generation, validation, functionality

**Fast**: Core tests run in ~1-2 minutes

**Maintainable**: Less code, clearer intent

**Sufficient**: Covers all critical paths without exhaustive permutation testing

---

## 🤝 Contributing

1. **Fork** the repository
2. **Create** a feature branch
3. **Make changes** in `template/` directory
4. **Test**: `just -f .template/justfile test`
5. **Submit** a pull request

When adding features:
- Update template files in `template/`
- Add/update tests in `.template/tests/`
- Update documentation

---

## 📚 Documentation

- **Using the template**: See above quick start
- **Template development**: [`.template/README.md`](.template/README.md)
- **Metatests**: [`.template/tests/README.md`](.template/tests/README.md)
- **Generated project docs**: Each project gets comprehensive docs

---

## ❓ FAQ

**Q: Why is the README in `template/` different?**
A: That README is for generated projects. This README is about the template repo itself.

**Q: Where do test projects get created?**
A: `.template/.test_projects/` - automatically cleaned up, git-ignored.

**Q: Can I test without installing?**
A: `just -f .template/justfile generate /tmp/test` creates a project you can inspect manually.

**Q: How do I test a specific configuration?**
A: Modify the test or use `copier copy --data include_docs=false ...`

**Q: Why uv instead of pip?**
A: Faster, modern (PEP 735), built-in lockfiles, better resolver. The template uses uv, so metatesting does too.

---

## 📄 License

MIT - See template/LICENSE (copied to generated projects)

---

**🎯 Ready to create a project?**
```bash
copier copy gh:SwarmSystemsLab/ssl_py_template my-project
```

**🛠️ Want to contribute?**
```bash
git clone <repo> && cd ssl_py_template
uv sync
just -f .template/justfile test
```
