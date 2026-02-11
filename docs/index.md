# {{ project_name }}

Welcome to the documentation for **{{ project_name }}**!

{{ description }}

## Overview

This project follows the **Swarm Systems Lab (SSL) Golden Path** - a standardized, battle-tested approach to Python project development that emphasizes:

- **⚡ Speed**: Lightning-fast tooling with `uv` and `ruff`
- **🔒 Quality**: Automated linting, testing, and security scanning
- **📦 Reproducibility**: Consistent environments across local dev, CI, and production
- **📚 Documentation**: Auto-generated API docs and comprehensive guides
- **🚀 Developer Experience**: One-command setup, clear task runners, and DevContainer support

## Quick Start

Get up and running in minutes:

```bash
# Clone the repository
git clone {{ repo_url }}
cd {{ project_name }}

# Setup development environment (installs uv if needed)
just setup

# Run tests to verify everything works
just test

# Start coding!
uv run python -c "import {{ package_name }}; print('Ready to go!')"
```

{% if include_docs %}
## Documentation Structure

- **[Golden Path](golden-path.md)**: Understanding the development approach and toolchain
- **[Usage Guide](usage.md)**: How to use {{ project_name }} in your projects
- **[API Reference](api.md)**: Complete API documentation
- **[Contributing](contributing.md)**: Guidelines for contributing
- **[Troubleshooting](troubleshooting.md)**: Solutions to common issues
{% endif %}

## Key Features

✨ **Modern Python Tooling**
:   Built with `uv`, `just`, `ruff`, and `hatch` for a streamlined developer experience

🧪 **Quality Assurance**
:   Pre-configured testing with `pytest`, type checking with `mypy`, and security scanning with `semgrep`

📦 **Standardized Structure**
:   Follows Python best practices with `src/` layout and PEP 517/660 compliance

🔄 **CI/CD Ready**
:   Gitea Workflows (GitHub Actions compatible) for automated testing and deployment

{% if use_docker %}
🐳 **DevContainer Support**
:   One-click development environment with all dependencies pre-configured
{% endif %}

{% if include_docs %}
📚 **Beautiful Documentation**
:   Auto-generated docs with MkDocs Material theme and `mkdocstrings`
{% endif %}

## Project Philosophy

{{ project_name }} embraces the SSL Golden Path philosophy:

1. **Consistency Over Configuration**: Standardized tooling reduces cognitive load
2. **Automation Over Repetition**: Let CI handle quality checks automatically
3. **Developer Experience First**: Fast tools, clear documentation, easy onboarding
4. **Reproducibility Everywhere**: Identical environments from dev to production

## Next Steps

- 📖 Read the [Golden Path Guide](golden-path.md) to understand the development workflow
- 🔧 Check the [Prerequisites](golden-path/prereqs.md) for system requirements
- 💻 Learn about the [Toolchain](golden-path/toolchain.md) and build process
{% if include_examples %}
- 🎯 Explore the [Examples](examples.md) to see {{ project_name }} in action
{% endif %}
- 🤝 Review [Contributing Guidelines](contributing.md) before making changes

## Support & Community

- 🐛 **Issues**: Report bugs or request features on [{{ repo_url }}]({{ repo_url }}/issues)
- 📧 **Contact**: {{ author_email }}
- 📄 **License**: {{ license }}

---

**Ready to dive in?** Start with the [Golden Path](golden-path.md) to set up your development environment!
