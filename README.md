# Dev-Stats Dashboard

A simple Flask-based web application that fetches GitHub user data, analyzes repositories, and displays usage statistics such as stars, forks, and language distribution.

## Features

- Search any GitHub user by username
- Show profile details and repository overview
- Calculate total stars and forks
- Show language usage distribution
- Store saved users in SQLite

## Project Structure

- `main.py` — Flask app entry point and route handler
- `db_core.py` — SQLite database helper functions
- `app/api.py` — GitHub API requests for user and repository data
- `app/calc.py` — Statistics and data preparation logic
- `app/templates/dashboard.html` — Frontend dashboard UI

## Requirements

- Python 3.8+
- Flask
- requests

## Setup

1. Create and activate a virtual environment:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

3. Make sure the database folder exists:

   ```powershell
   if (-Not (Test-Path .\db)) { New-Item -ItemType Directory -Path .\db }
   ```

## Run the Application

```powershell
python main.py
```

Open the app in your browser at:

```text
http://127.0.0.1:5000/
```

## Notes

- The app uses GitHub API endpoints to fetch live user and repository data.
- Saved users are stored locally in SQLite for quick access from the dashboard.
- The repository data-saving logic is currently a planned enhancement and may be completed later. 