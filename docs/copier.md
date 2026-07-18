# Template Isolation - Design Document

## Problem

The original template metatesting implementation had critical design flaws:

1. **`scripts/ci/test_template.sh`** was in a directory that gets copied to generated projects
2. **`test-template` command** in `justfile` would appear in all generated projects
3. **`template-requirements.txt`** at root could cause confusion
4. **Template development files** were mixed with template content

## Solution: Complete Isolation with `.template/` Directory

All template development infrastructure is now **completely isolated** in a dedicated `.template/` directory that is **never copied** to generated projects.

### Directory Structure

```
.template/                          # TEMPLATE DEV ONLY (excluded from copier)
├── justfile                        # Template development commands
├── README.md                       # Template developer documentation
├── requirements.txt                # Template development dependencies
├── scripts/
│   └── test_template.sh           # Template test runner
└── tests/                          # Template metatests
    ├── conftest.py
    ├── __init__.py
    ├── README.md
    ├── test_template_integration.py
    └── test_template_variants.py
```

### Exclusion Configuration

**copier.yml:**
```yaml
_copier_conf:
    exclude:
        - .template/                              # Entire directory excluded
        - .gitea/workflows/template-metatests.yml # Template CI excluded
```

### What Gets Copied vs. What Stays

**✅ Copied to Generated Projects:**
- `scripts/ci/*.sh` (except test_template.sh - now removed)
- `justfile` (project version, no template commands)
- `pyproject.toml`
- `.gitea/workflows/ci.yml, docs.yml, publish.yml`
- All `src/`, `tests/`, `docs/` content

**❌ NOT Copied (Template-Only):**
- `.template/` (entire directory)
- `.gitea/workflows/template-metatests.yml`

### Benefits of This Design

1. **🔒 Complete Isolation**: Template development never leaks into projects
2. **🧹 Clean Separation**: Clear boundary between template and content
3. **📦 Self-Contained**: All template tools in one logical location
4. **🚀 Easy to Use**: `just -f .template/justfile test`
5. **📚 Well-Documented**: Everything explained in `.template/README.md`
6. **✅ Standard Practice**: Follows patterns from other template repositories

### Usage

**For Template Developers:**
```bash
# All commands use the .template/justfile
just -f .template/justfile test          # Run metatests
just -f .template/justfile setup         # Install dependencies
just -f .template/justfile generate-test # Generate test project
just -f .template/justfile help          # See all commands
```

**For Generated Projects:**
```bash
# Projects have their own justfile (no template commands)
just test        # Run project tests
just lint        # Lint project code
# ... etc (no test-template command)
```

### Migration Summary

**Moved:**
- `template_tests/` -> `.template/tests/`
- `template-requirements.txt` -> `.template/requirements.txt`
- `TEMPLATE_DEVELOPMENT.md` -> `.template/README.md`
- `scripts/ci/test_template.sh` -> `.template/scripts/test_template.sh`

**Created:**
- `.template/justfile` (new, template-specific commands)
- `TEMPLATE.md` (root-level template documentation)

**Updated:**
- `copier.yml` (exclude `.template/`)
- `justfile` (removed `test-template` command)
- `.gitea/workflows/template-metatests.yml` (updated paths)
- All documentation (updated paths and references)

**Removed:**
- `scripts/ci/test_template.sh` (moved to `.template/scripts/`)
- `test-template` command from main justfile

### Verification

To verify the isolation works:

```bash
# 1. Generate a test project
just -f .template/justfile generate-test /tmp/test-proj

# 2. Verify .template/ is NOT present
ls /tmp/test-proj/.template/  # Should not exist

# 3. Verify justfile has no template commands
grep "test-template" /tmp/test-proj/justfile  # Should return nothing

# 4. Verify project works normally
cd /tmp/test-proj && uv sync --group dev && pytest
```

## Design Principles Applied

1. **Separation of Concerns**: Template development vs. project content
2. **Least Surprise**: Generated projects are clean and focused
3. **Maintainability**: Easy to find and update template dev files
4. **Discoverability**: Clear documentation hierarchy
5. **Standard Practice**: Follows community conventions for template repos

## Future Considerations

- `.template/` could hold other template-only files as needed
- Template version information could live in `.template/`
- Template contribution guidelines in `.template/CONTRIBUTING.md`
- Migration scripts in `.template/migration/` for template updates

## References

- Copier exclusion docs: https://copier.readthedocs.io/en/stable/creating/#excluding-files
- Similar patterns in other templates:
  - Python Copier templates often use `.copier/` or `.template/`
  - Cookiecutter uses `{{cookiecutter.project_slug}}/` structure
  - Best practice: Keep template dev separate from content
