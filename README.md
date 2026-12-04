# Crime Management System

## Run in VS Code (Terminal > New Terminal)

Windows (PowerShell):
```
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python create_admin.py admin admin@example.com Admin@123
python run.py
```
(If activation is blocked: `Set-ExecutionPolicy -Scope Process Bypass`, then activate again.)

macOS / Linux:
```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python create_admin.py admin admin@example.com Admin@123
python run.py
```
Open http://127.0.0.1:5000. In VS Code, pick the `.venv` interpreter (Ctrl+Shift+P > Python: Select Interpreter) or press F5 to use the "Run Flask app" launch config.

Status-update emails need your Gmail app password in `app/__init__.py`; without it the status still changes and a note says the email failed.

## Deploy on Vercel

The repo includes `pyproject.toml` (entrypoint `app:app`). Static files are in `public/static`.

1. Push to GitHub and import the repo at vercel.com/new.
2. In the Vercel project, go to Storage, create a Postgres database (Neon) and connect it. This sets `DATABASE_URL`/`POSTGRES_URL` for you. Without it the app falls back to temporary storage that is wiped regularly.
3. In Settings > Environment Variables add: `SECRET_KEY` (any long random string), `ADMIN_EMAIL` and `ADMIN_PASSWORD` (an admin is created on first start), and optionally `MAIL_USERNAME` / `MAIL_PASSWORD` for status emails.
4. Redeploy.

Uploaded record photos are stored in the database, so they work on Vercel. If you upgraded from the earlier version locally, delete `instance/site.db` once so the new columns are created.
