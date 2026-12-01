# Employee Leave Tracker API — Starter

This is the application starter for **Milestone 1** of Assignment 01. It is intentionally simple: sample data is hard-coded, and there is no database or authentication.

## Prerequisites
- Python 3.10+ (Python 3.11 recommended)
- Git

## Run locally

1. Open a terminal in the `leave_tracker_api` folder.
2. Create and activate a virtual environment:
   - Windows PowerShell: `py -m venv .venv` then `\.venv\Scripts\Activate.ps1`
   - macOS/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
3. Install dependencies: `python -m pip install -r requirements.txt`
4. Start the app: `python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000`
5. Open the endpoint URLs listed below in a browser.


## Endpoints to verify
- `http://127.0.0.1:8000/`
- `http://127.0.0.1:8000/health`
- `http://127.0.0.1:8000/version`
- `http://127.0.0.1:8000/employees`
- `http://127.0.0.1:8000/leaves`
- Interactive API docs: `http://127.0.0.1:8000/docs`

## Milestone 1 tasks
- Run the application and verify all endpoints.
- Explore the files and understand what each one does.
- Create a new Git repository for this project and push it to your GitHub account.
- Write down any questions or observations before moving on.

Do not add Docker, AWS resources, or Terraform yet. Those belong to later milestones.
