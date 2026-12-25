# IT Helpdesk Ticket System

Create a record, update its status, view dashboard counts, and delete it. SQLite stores records locally. Single-user demo; no authentication or deployment configuration.

## Windows setup

```powershell
py -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe app.py
```
Open http://127.0.0.1:5000 in your browser. Stop with Ctrl+C.

## Tests
```powershell
.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.venv\Scripts\python.exe -m pytest
```

## Portfolio
Explain the routes, data flow and limitations. Customize and test before publishing. This is a local learning project, not production software.
