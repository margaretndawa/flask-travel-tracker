"""HTTP smoke tests using a disposable copy of the Flask application.

From the repository root (with Flask and Flask-SQLAlchemy installed):
    python -m unittest discover -s tests -v
"""

import importlib.util
from pathlib import Path
import shutil
import sys
import tempfile
import unittest


PROJECT = Path(__file__).resolve().parents[1] / "Лабораторная работа №9"


class TravelTrackerTests(unittest.TestCase):
    def setUp(self):
        # The application fixes its database URI at import time, so load a
        # temporary copy rather than connecting to the repository's database.
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        shutil.copy2(PROJECT / "app.py", root / "app.py")
        shutil.copytree(PROJECT / "templates", root / "templates")

        name = "_travel_tracker_test_app"
        spec = importlib.util.spec_from_file_location(name, root / "app.py")
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        self.addCleanup(sys.modules.pop, name, None)
        spec.loader.exec_module(module)

        self.app = module.app
        self.app.config["TESTING"] = True
        self.db = module.db
        self.Visit = module.Visit
        self.client = self.app.test_client()

        with self.app.app_context():
            engine = self.db.engine
            database = Path(engine.url.database).resolve()
            # Fail before creating tables or modifying data if isolation fails.
            self.assertTrue(database.is_relative_to(root.resolve()))
            self.addCleanup(engine.dispose)
            self.db.create_all()

    def test_add_visit_and_format_date(self):
        response = self.client.post(
            "/", data={"town": "Lusaka", "visit_date": "2026-04-09"},
            follow_redirects=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Lusaka", response.data)
        self.assertIn(b"09.04.2026", response.data)
        with self.app.app_context():
            visit = self.Visit.query.one()
            self.assertEqual(visit.visit_date, "2026-04-09")

    def test_missing_required_fields_do_not_create_visit(self):
        for form in ({"town": "Lusaka"}, {"visit_date": "2026-04-09"}):
            with self.subTest(form=form):
                response = self.client.post("/", data=form)
                self.assertEqual(response.status_code, 302)
        with self.app.app_context():
            self.assertEqual(self.Visit.query.count(), 0)

    def test_clear_removes_all_visits(self):
        for town in ("Lusaka", "Tambov"):
            self.client.post(
                "/", data={"town": town, "visit_date": "2026-04-09"}
            )
        with self.app.app_context():
            self.assertEqual(self.Visit.query.count(), 2)

        response = self.client.post("/clear", follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn("Пока записей нет".encode("utf-8"), response.data)
        with self.app.app_context():
            self.assertEqual(self.Visit.query.count(), 0)


if __name__ == "__main__":
    unittest.main()
