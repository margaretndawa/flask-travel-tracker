# Travel visit tracker

An academic Python web application for recording visited towns and visit dates. It demonstrates server-rendered pages, form handling and persistent storage.

## Implementation

- Flask handles GET and POST requests and renders HTML templates.
- Flask-SQLAlchemy maps visit records to a SQLite database.
- Users can add visits, view recorded visits and clear the list.
- Dates are formatted for display.

## Run locally

From the repository root:

```sh
cd 'Лабораторная работа №9'
python -m venv .venv
source .venv/bin/activate
python -m pip install Flask Flask-SQLAlchemy
python app.py
```

Open the local address printed by Flask (normally http://127.0.0.1:5000). The application creates its database on startup. The commands above assume macOS or Linux.

## Status and limitations

This is coursework. The development server runs in debug mode; it is not intended for public deployment. Authentication, production configuration, robust input validation and automated tests are not included in the current implementation.
