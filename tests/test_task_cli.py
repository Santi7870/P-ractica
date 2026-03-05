import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from src.task_cli import add_task, complete_task, load_tasks


class TaskCliTests(unittest.TestCase):
    def test_add_and_complete_task(self):
        with TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "tasks.json"

            task_id = add_task("Learn git branching", db_path)
            self.assertEqual(task_id, 1)

            tasks = load_tasks(db_path)
            self.assertEqual(len(tasks), 1)
            self.assertFalse(tasks[0]["done"])

            result = complete_task(1, db_path)
            self.assertTrue(result)
            self.assertTrue(load_tasks(db_path)[0]["done"])

    def test_add_task_rejects_empty_text(self):
        with TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "tasks.json"
            with self.assertRaises(ValueError):
                add_task("   ", db_path)


if __name__ == "__main__":
    unittest.main()
