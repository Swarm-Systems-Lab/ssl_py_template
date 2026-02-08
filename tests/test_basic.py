import {{ package_name }}


def test_hello():
    """Test the hello function"""
    result = {{ package_name }}.hello()
    assert isinstance(result, str)
    assert "Hello from {{ package_name }}" in result
