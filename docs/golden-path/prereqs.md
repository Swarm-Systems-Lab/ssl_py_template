```markdown
# Prerequisites (Linux host & DevContainer)

This project is optimized for **Linux (Ubuntu/Debian)** environments. For other operating systems, we exclusively support development via **DevContainers**.

## 🚀 Option 1: DevContainer (Recommended)

This is the easiest way to get started. It uses Docker to create a perfect mirror of the production environment, including all C++ libraries and tools.

**Requirements**:
- Docker installed and running.
- [Visual Studio Code](https://code.visualstudio.com/).
- [Dev Containers extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers) for VS Code.

**Setup**:
1. Clone the repository.
2. Open the folder in VS Code.
3. When prompted "Reopen in Container", click **Yes**.
4. Once loaded, the environment is fully ready. Run `just setup` in the terminal inside VS Code.

## 🐧 Option 2: Host Installation (Linux Only)

If you prefer to run directly on your host machine, ensure you have the following system packages:

### Install system packages

Run these commands on Ubuntu 22.04+ or Debian:

```bash
sudo apt update
sudo apt install -y build-essential cmake pkg-config git curl python3.10 python3.10-venv python3.10-dev python3-pip ninja-build libeigen3-dev gdb
```

### Install Project Tools (`uv` & `just`)

We use `uv` for Python management and `just` as a task runner.

**Install `uv`**:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Install `just`**:
```bash
# Via pre-built binary
curl --proto '=https' --tlsv1.2 -sSf https://just.systems/install.sh | bash -s -- --to ~/bin
# Ensure ~/bin is in your PATH
```

## Clone and Setup

After installing the prerequisites, run the project sync:

```bash
git clone <repo-url>
cd {{ project_name }}
just setup
```

The `just setup` command will:
1. Create a `.venv` using `uv`.
2. Sync all dependencies for development and documentation.
3. Install the package in editable mode (`pip install -e .`).
4. Initialize `pre-commit` hooks.

## Troubleshooting

- **Python version**: The project requires Python 3.10+. `uv` will attempt to find/install it automatically.
- **C++ compilation**: If you see errors related to `Eigen` or `pybind11`, ensure `build-essential` and `cmake` are correctly installed.
- **Permission errors**: Avoid using `sudo` with `uv` or `pip` inside the virtual environment.

---

**Note**: Host-based development is only supported on Linux. Windows and macOS users should use **Option 1 (DevContainer)** to ensure compatibility with the project's C++ and CI/CD requirements.

```
