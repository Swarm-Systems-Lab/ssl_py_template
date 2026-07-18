"""Focused template generation tests."""

import shutil
from pathlib import Path

from conftest import make_project, run_cmd, run_just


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


def test_disabled_features_omit_their_files():
    """Turning off a dev-tooling flag should drop the files it owns."""
    project_path = make_project(
        "disabled_features",
        data={
            "include_tests": "false",
            "include_lint": "false",
            "include_typecheck": "false",
            "include_pre_commit": "false",
            "include_security": "false",
            "include_ci": "false",
        },
    )
    try:
        assert not (project_path / "tests").exists()
        assert not (project_path / ".pre-commit-config.yaml").exists()
        assert not (project_path / ".semgrep.yml").exists()
        assert not (project_path / ".github" / "workflows" / "ci.yml").exists()

        pyproject = (project_path / "pyproject.toml").read_text()
        assert "ruff" not in pyproject
        assert "pytest" not in pyproject
        assert "pre-commit" not in pyproject
        assert '"ty>=' not in pyproject

        justfile = (project_path / "justfile").read_text()
        assert "\nlint:" not in justfile
        assert "\ntypecheck:" not in justfile
        assert "\npre-commit:" not in justfile
        assert "\nsecurity:" not in justfile
        assert "\ntest:" not in justfile
    finally:
        shutil.rmtree(project_path, ignore_errors=True)


def test_default_features_keep_their_files(project_path: Path):
    """Sanity check the inverse: defaults (all flags on) keep everything."""
    assert (project_path / "tests").exists()
    assert (project_path / ".pre-commit-config.yaml").exists()
    assert (project_path / ".semgrep.yml").exists()
    assert (project_path / ".github" / "workflows" / "ci.yml").exists()


def test_license_file_matches_chosen_license():
    """The LICENSE file content should vary by the `license` answer, not just
    its `{{ author_name }}` substitution (regression test - it used to be
    static MIT text regardless of the chosen SPDX license)."""
    markers = {
        "MIT": "MIT License",
        "GPL-3.0-or-later": "GNU GENERAL PUBLIC LICENSE",
        "Apache-2.0": "Apache License",
        "BSD-3-Clause": "BSD 3-Clause License",
    }
    for license_id, marker in markers.items():
        project_path = make_project(f"license_{license_id}", data={"license": license_id})
        try:
            text = (project_path / "LICENSE").read_text()
            assert marker in text[:200], f"{license_id}: unexpected LICENSE content"
            assert "Your Name" in text
            other_markers = [m for lid, m in markers.items() if lid != license_id]
            assert not any(m in text for m in other_markers)
        finally:
            shutil.rmtree(project_path, ignore_errors=True)


def test_simulator_project_kind_files_created():
    """project_kind=simulator should add notebook/research scaffolding and omit
    package-only files, while keeping the same configurable dev tooling."""
    project_path = make_project("simulator_kind", data={"project_kind": "simulator"})
    try:
        expected_paths = [
            Path("notebooks") / "template.ipynb",
            Path("output") / ".gitkeep",
            Path("src") / "my_awesome_project" / "controllers" / "example_controller.py",
            Path("src") / "my_awesome_project" / "robot_models" / "example_robot.py",
            Path("tests") / "test_basic.py",
        ]
        for rel_path in expected_paths:
            assert (project_path / rel_path).exists(), f"Missing {rel_path}"

        # Visualization lives in the separate ssl_vista package, not in generated projects.
        assert not (project_path / "src" / "my_awesome_project" / "visualization").exists()

        # Package-only scaffolding is absent for the simulator flavor
        assert not (project_path / ".devcontainer").exists()
        assert not (project_path / "docs").exists()
        assert not (project_path / "mkdocs.yml").exists()
        assert not (project_path / ".github" / "workflows" / "docs.yml").exists()
        assert not (project_path / ".github" / "workflows" / "publish.yml").exists()

        pyproject = (project_path / "pyproject.toml").read_text()
        assert "ssl_simulator[examples]" in pyproject
        assert "jupyterlab" in pyproject

        justfile = (project_path / "justfile").read_text()
        assert "\nnotebook:" in justfile
        assert "\nclean-notebooks:" in justfile
        assert "\npublish:" not in justfile
    finally:
        shutil.rmtree(project_path, ignore_errors=True)


def test_simulator_project_kind_can_setup_lint_and_test():
    """The simulator flavor's controllers/robot_models scaffolding should install,
    lint clean, and run an end-to-end ECS simulation in its generated tests."""
    project_path = make_project("simulator_kind_setup", data={"project_kind": "simulator"})
    try:
        run_just("setup", project_path)
        assert (project_path / "uv.lock").exists()
        run_just("lint", project_path)
        run_just("test", project_path)
    finally:
        shutil.rmtree(project_path, ignore_errors=True)
