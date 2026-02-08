"""
{{ description }}
"""

try:
    from ._version import version as __version__
except ImportError:
    __version__ = "unknown"


def hello() -> str:
    """A simple hello function."""
    return f"Hello from {{ package_name }}!"

# Set up inheritance for Lie groups
# This allows isinstance(so3, LieGroup) to work correctly
SO3.__bases__ = (LieGroup,)
SE3.__bases__ = (LieGroup,)
SE3_2.__bases__ = (LieGroup,)

# Re-export main classes for easier access
__all__ = [
    "SE3",
    "SE3_2",
    "SO3",
    "LieGroup",
    "__version__",
]
