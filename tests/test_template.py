"""Focused template generation tests."""

from pathlib import Path

from conftest import run_cmd, run_just


def test_project_files_created(project_path: Path):
    """Generate a default project and verify core files exist."""
    expected_paths = [
        Path("pyproject.toml"),
        Path("README.md"),
        Path("justfile"),
        Path("LICENSE"),
        Path("src") / "my_awesome_project" / "__init__.py",
        Path("tests") / "test_basic.py",
    ]

    for rel_path in expected_paths:
        assert (project_path / rel_path).exists(), f"Missing {rel_path}"


def test_git_repo_initialized(project_path: Path):
    """Verify the generated project has a usable git repository."""
    assert (project_path / ".git").is_dir()
    run_cmd("git status -sb", cwd=project_path)


def test_project_can_setup_and_run_tests(project_path: Path):
    """Ensure the generated just workflow can lock dependencies and run tests."""
    run_just("setup", project_path)
    assert (project_path / "uv.lock").exists()
    run_just("test", project_path)
