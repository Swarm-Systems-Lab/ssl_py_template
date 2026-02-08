# {{ project_name }}

{{ description }}

## Installation

```bash
pip install {{ project_name }}
```

## Usage

```python
import {{ package_name }}

# Example usage
result = {{ package_name }}.hello()
print(result)
```

## Development

This project follows the golden path developer setup.

- Use `uv` for dependency management.
- Run `uv sync --group dev` to install development dependencies.
- Use `ruff` for linting and formatting.
- Run tests with `pytest`.

{% if include_docs %}
## Documentation

Documentation is available at [{{ repo_url }}/blob/main/docs]({{ repo_url }}/blob/main/docs) or build locally with `mkdocs serve`.
{% endif %}

{% if include_examples %}
## Examples

See the [examples/](examples/) directory for usage examples.
{% endif %}

## License

{{ license }}
