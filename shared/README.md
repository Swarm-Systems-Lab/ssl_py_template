# Shared Resources

This directory contains shared scripts and utilities that all projects following the `ssl-py-platform` architecture should use. Instead of duplicating these scripts in every project, they are centralized here for consistency and easier maintenance.

## Structure

```
shared/
├── ci/              # CI/CD environment and workflow utilities
├── publish/         # Build and publishing scripts
└── docs/            # Documentation validation scripts
```

## How to Use These Scripts in Your Project


If your project is outside the template structure, you can reference the scripts directly from this repository:

```bash
curl -o scripts/ci/setup-env.sh https://your-gitea-server/ssl-py-platform/raw/main/shared/ci/setup-env.sh
chmod +x scripts/ci/setup-env.sh
```

## Script Details

### CI - `shared/ci/`

- **`_env.sh`** - Helper functions to activate project virtual environments
- **`setup-env.sh`** - Bootstrap script to set up development environment using `uv`
- **`test_workflows.sh`** - Local workflow testing using `act`

### Publish - `shared/publish/`

- **`build.sh`** - Build distribution artifacts using `tox`
- **`publish.sh`** - Publish to PyPI using `uv publish`
- **`publish_ci.sh`** - CI-friendly publish using `twine`

### Docs - `shared/docs/`

- **`validate_docs.sh`** - Validate built documentation structure and HTML output

## Integration in CI/CD Workflows

These scripts are designed to be called from Gitea Actions workflows. Example:

```yaml
name: Test
on: [push]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Setup environment
        run: ./shared/ci/setup-env.sh --extras test
      - name: Run tests
        run: |
          source .venv/bin/activate
          just test
```

## Contributing

When adding new shared scripts:

1. Ensure they work independently across different projects
2. Use relative paths that work both from template and standalone contexts
3. Add documentation here explaining the script's purpose and usage
4. Test in multiple project contexts before committing
