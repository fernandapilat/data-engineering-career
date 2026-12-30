# Python Virtual Environments — Summary

## Why Virtual Environments Matter
- Installing packages globally with `pip install` can cause version conflicts across projects.
- Upgrading a shared library (for example, moving from Flask 0.12 to a newer release) can introduce breaking changes or deprecations that break older apps and force refactoring.
- Python's built-in `venv` module isolates dependencies per project, giving each project its own "toolbox" separate from the system Python installation.

## Creating and Activating a Virtual Environment
1. Create and enter the project directory:
   ```bash
   mkdir new_project
   cd new_project/
   ```
2. Create the virtual environment (commonly named `venv`):
   ```bash
   python3 -m venv venv
   ```
   *(IDEs like PyCharm can create this automatically.)*
3. Activate the environment:
   - **Linux / macOS / WSL:**
     ```bash
     source venv/bin/activate
     ```
   - **Windows:**
     ```powershell
     venv\Scripts\Activate
     ```
4. Install project dependencies with `pip install <package>` without affecting other projects.

## Replicating Environments & Deactivating
- Export installed packages to a lock/manifest file:
  ```bash
  pip freeze > requirements.txt
  ```
  Example contents:
  ```text
  flake8==3.7.9
  Flask==1.1.2
  Flask-API==2.0
  ```
- Recreate the environment on another machine:
  ```bash
  pip install -r requirements.txt
  ```
- Exit the virtual environment:
  ```bash
  deactivate
  ```

## Key Takeaway
Use a dedicated virtual environment for each project to avoid dependency conflicts and keep setups reproducible.