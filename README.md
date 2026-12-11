# DevVault
<img width="1010" height="732" alt="image" src="https://github.com/user-attachments/assets/0ad6b098-6ec8-496b-bbe5-376ece27891b" />
<img width="1027" height="720" alt="image" src="https://github.com/user-attachments/assets/5beb6b7b-0efd-4aed-9c5d-69f8b47beaf5" />

A personal developer productivity workspace built with **Python, Flask, SQLite, HTML, CSS and vanilla JavaScript**. Save reusable code, track coding goals, organise learning resources and log coding time — all in one responsive dark dashboard.

## Features

- **Snippet vault:** Create, search, filter by language, copy and delete code snippets.
- **Coding goals:** Set a target, track progress and remove completed or outdated goals.
- **Resource library:** Save documentation, tutorials and tools with categories.
- **Activity dashboard:** View saved-item counts and a seven-day coding-time chart.
- **Session logging:** Record the minutes spent coding each day.
- **Theme toggle:** Switch between dark and light themes.
- **Responsive layout:** Sidebar and cards adapt to smaller screens.
- **Persistent storage:** SQLite stores snippets, goals, resources and coding activity.

## Tech stack

| Layer | Technology |
|---|---|
| Backend | Python, Flask |
| Database | SQLite, Flask-SQLAlchemy |
| Frontend | HTML5, CSS3, JavaScript (ES6) |
| API | JSON REST-style routes |

## Project structure

```text
DevVault/
├── app.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
├── templates/
│   └── index.html
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── app.js
```

## Run locally

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/DevVault.git
cd DevVault
```

### 2. Create and activate a virtual environment

**Windows PowerShell / CMD**
```bash
python -m venv .venv
.venv\\Scripts\\activate
```

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Start the app

```bash
python app.py
```

Open **http://127.0.0.1:5000** in your browser. The SQLite database is created automatically on first run.

## API overview

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/dashboard` | Dashboard stats and weekly activity |
| GET, POST | `/api/snippets` | List, search and create snippets |
| DELETE | `/api/snippets/<id>` | Delete a snippet |
| GET, POST | `/api/goals` | List and create goals |
| POST | `/api/goals/<id>/increment` | Increment goal progress |
| DELETE | `/api/goals/<id>` | Delete a goal |
| GET, POST | `/api/resources` | List and create resources |
| DELETE | `/api/resources/<id>` | Delete a resource |
| POST | `/api/coding-session` | Log coding minutes |
| GET | `/health` | Basic health check |

## Customisation ideas

- Add snippet editing and syntax highlighting.
- Add user accounts and private workspaces.
- Add streak tracking and monthly charts.
- Add export/import for snippets (JSON or ZIP).
- Add tags as a separate database model.
- Add automated tests with `pytest`.

## Notes

- This is a local-first portfolio project, not a production multi-user service.
- The Flask development server is intended for local development only.
- Do not store passwords, API keys or other secrets in snippets.
- For public deployment, configure a production server, secret key, CSRF protection, authentication, input limits and stricter URL validation.

## License

MIT — see [LICENSE](LICENSE).
