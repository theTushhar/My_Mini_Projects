# AgnoTextAnalyser

## Basic `uv` Commands

`uv` is an extremely fast Python package and project manager, written in Rust.

### Project Initialization

- `uv init`: Initialize a new project in the current directory.

### Dependency Management

- `uv add <package>`: Add a package to the project's dependencies (e.g., `uv add agno python-dotenv`).
- `uv add --dev <package>`: Add a package as a development dependency.
- `uv remove <package>`: Remove a package from the project's dependencies.
- `uv sync`: Sync the project's dependencies with the `pyproject.toml` file.

### Virtual Environment

- `uv venv`: Create a new virtual environment.
- `.venv\Scripts\activate`: Activate the virtual environment (Windows).
- `source .venv/bin/activate`: Activate the virtual environment (macOS/Linux).

### Running Scripts

- `uv run <script.py>`: Run a Python script in the project's environment.
- `uv run python -m <module>`: Run a Python module.

### Python Version Management

- `uv python install <version>`: Install a specific version of Python.
- `uv python list`: List available Python versions.
