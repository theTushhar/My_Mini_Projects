# FastAPI Todo CRUD App

This is a simple Todo CRUD (Create, Read, Update, Delete) application built with FastAPI.

## Features

- Create, read, update, and delete todo items
- Data stored in a local JSON file (`db.json`)
- RESTful API endpoints

## Project Structure

```
FastApi/
├── main.py              # FastAPI app entry point
├── _app.py              # (If present) Additional app logic
├── db.json              # JSON file for storing todos
├── models/              # Pydantic models (e.g., Todo)
├── routes/              # API route definitions
└── ...
```

## Requirements

- Python 3.8+
- FastAPI
- Uvicorn

## Installation

1. Clone the repository:
   ```
   git clone <repo-url>
   cd FastApi
   ```
2. (Recommended) Create a virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate  # On Windows
   source venv/bin/activate  # On Linux/Mac
   ```
3. Install dependencies:
   ```
   pip install fastapi uvicorn
   ```

## Running the Server

You can start the server using either command:

```
uvicorn main:app --reload
```

or (if you have the FastAPI CLI):

```
fastapi dev main.py
```

The API will be available at: [http://127.0.0.1:8000](http://127.0.0.1:8000)

## API Endpoints

- `POST   /api/v1/create` - Create a new todo
- `GET    /api/v1/` - Get all todos
- `GET    /api/v1/{id}` - Get a todo by ID
- `PUT    /api/v1/{id}` - Update a todo by ID
- `PATCH  /api/v1/{id}` - Toggle completion status
- `DELETE /api/v1/{id}` - Delete a todo by ID

## Notes

- Todos are stored in `db.json`. This file is ignored by git.
- For production, consider using a real database.
