# Mini Example 01 - Hello Agent

Basic agent setup using Agno and Ollama.

## Setup

1. **Navigate to the project directory:**
   ```bash
   cd AGNO_Examples/Mini_Examples/01_hello_agent
   ```

2. **Initialize local environment:**
   ```bash
   uv venv
   ```

3. **Install dependencies:**
   ```bash
   uv pip install -r requirements.txt
   ```

4. **Configuration:**
   - Copy `.env.example` to `.env` and configure your settings.

## Run

```bash
uv run python main.py
```

## Notes

- Ensure `ollama` is running if you are using it locally.
- If Pylance shows import errors, select the workspace interpreter (`.venv/Scripts/python.exe`).
