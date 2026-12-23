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

Open the local address printed by Flask (normally http://127.0.0.1:5000). The application creates its database on startup. The commands above assume macOS or Linux. With Flask-SQLAlchemy 3.x, the SQLite database is stored at `instance/cities.db` relative to the application directory.

## Manual smoke test

After starting the application locally:

1. Open the homepage and submit a town and a visit date.
2. Confirm the new visit appears in the list and that the date is displayed as `DD.MM.YYYY`.
3. Restart the development server and reload the homepage to check that the record persists.
4. In a disposable local database, submit the clear action and verify that the list is empty. This operation deletes all visit records.

These checks are a manual verification procedure, not an automated test suite. The application was inspected to prepare these steps; they have not been executed as part of this documentation update.

## Status and limitations

This is coursework. The development server runs in debug mode; it is not intended for public deployment. Authentication, production configuration, robust input validation and automated tests are not included in the current implementation.
