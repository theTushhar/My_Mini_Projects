# My_Mini_Projects

Repository of multiple mini projects/apps, each in its own folder.

## Included projects

1. `AgnoTextAnalyser` (Python)
   - AI text analysis utilities
   - `pyproject.toml` + `dotenv` + Agno framework
2. `ExcelParserAndAnalyser` (Java/Maven)
   - Excel parsing + analysis service
   - `mvnw` build
3. `FastApiTodoApp` (Python/FastAPI)
   - TODO CRUD API
   - `db.json` persistence

## Quick start

### AgnoTextAnalyser

```powershell
cd AgnoTextAnalyser
. .venv\Scripts\Activate.ps1
pip install -e .
uv install   # if using uv workflow
uv run python Mini_Examples/03/main.py
# or python Mini_Examples/03/main.py

# if you want pylance to resolve imports:
# install & set interpreter to this .venv in VS Code.
```

### ExcelParserAndAnalyser

```powershell
cd ExcelParserAndAnalyser
./mvnw clean package
./mvnw test
```

### FastApiTodoApp

```powershell
cd FastApiTodoApp
python -m venv .venv
. .venv\Scripts\activate
pip install fastapi uvicorn
uvicorn main:app --reload
```

## CONTRIBUTING

- Add each mini app into a dedicated top-level folder.
- Include a `README.md` in each app with setup/run steps.
- Maintain separate virtualenv or build artifacts inside ignored folders.
