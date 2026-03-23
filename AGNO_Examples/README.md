# Mini AI/ML Projects

A collection of mini projects exploring AI agents, LLMs, and ML concepts using [Agno](https://github.com/agno-ai/agno).

## 📁 Project Structure

This workspace is designed as a collection of independent projects. Each mini example in `Mini_Examples/` is its own project with its own `.venv` and dependencies.

| #   | Project          | Description                  | Path |
| --- | ---------------- | ---------------------------- | ---- |
| 01  | Hello Agent      | Basic agent setup using Ollama | `Mini_Examples/01_hello_agent` |
| 02  | Web Search Agent | Agent with search capability using OpenAI | `Mini_Examples/02_web_search_agent` |
| 03  | Multi Agent      | Multi-agent collaboration using Claude | `Mini_Examples/03_multi_agent` |

## 🛠️ Setup & Running (Project-per-folder)

For each mini example, follow these steps:

1. **Navigate to the example folder:**
   ```bash
   cd Mini_Examples/01_hello_agent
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
   - Copy `.env.example` to `.env` and add your API keys or local model settings.

5. **Run the project:**
   ```bash
   uv run python main.py
   ```

## 📌 Development Notes

- Use `uv` for environment management.
- Each folder is independent; no parent-level `uv sync` is required.
- If using VS Code, select the interpreter from the local `.venv/Scripts/python.exe` within each project folder.
