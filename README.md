# TaskFlow — College To-Do Web Application

A complete Django application with authentication, dashboard, task CRUD, search, filters, sorting, due dates, priorities, categories, responsive UI, admin panel and automated ownership tests.

## Run locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/

## Run tests

```bash
python manage.py test
```

## Demo data (optional)

Register normally from the UI, then add tasks. Admin is available at `/admin/` after creating a superuser.

## Main modules

- `accounts`: registration, profile and password change
- `tasks`: dashboard, CRUD, search, filters, sorting and task ownership
- `templates`: responsive Bootstrap-based interface
- `static`: custom visual design and small JavaScript enhancement

## College demonstration flow

1. Register a new account.
2. Show the dashboard counters.
3. Add tasks with different categories and priorities.
4. Search and filter the task list.
5. Edit and complete a task.
6. Show that another user cannot access the first user's task.
7. Open Django Admin.

## Production note

The packaged settings are intentionally configured for local college demonstration. Before internet deployment, move `SECRET_KEY` to an environment variable, set `DEBUG=False`, configure `ALLOWED_HOSTS`, use HTTPS, and use a production server.
