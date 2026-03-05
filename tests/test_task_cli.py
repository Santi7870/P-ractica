import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from src.task_cli import (
    add_task,
    complete_task,
    delete_task,
    edit_task,
    load_tasks,
    reopen_task,
    task_stats,
)


class TaskCliTests(unittest.TestCase):
    def test_task_lifecycle_and_stats(self):
        with TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "tasks.json"

            first_id = add_task("Learn git branching", db_path)
            second_id = add_task("Practice merge and rebase", db_path)
            self.assertEqual(first_id, 1)
            self.assertEqual(second_id, 2)

            self.assertTrue(complete_task(1, db_path))
            stats = task_stats(db_path)
            self.assertEqual(stats, {"total": 2, "completed": 1, "pending": 1})

            self.assertTrue(reopen_task(1, db_path))
            stats = task_stats(db_path)
            self.assertEqual(stats, {"total": 2, "completed": 0, "pending": 2})

            self.assertTrue(delete_task(2, db_path))
            self.assertFalse(delete_task(99, db_path))
            self.assertEqual(len(load_tasks(db_path)), 1)

    def test_add_task_rejects_empty_text(self):
        with TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "tasks.json"
            with self.assertRaises(ValueError):
                add_task("   ", db_path)

    def test_edit_task_updates_description(self):
        with TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "tasks.json"
            task_id = add_task("Old text", db_path)

            self.assertTrue(edit_task(task_id, "New text", db_path))
            tasks = load_tasks(db_path)
            self.assertEqual(tasks[0]["description"], "New text")

            self.assertFalse(edit_task(99, "Does not exist", db_path))

    def test_edit_task_rejects_empty_text(self):
        with TemporaryDirectory() as temp_dir:
            db_path = Path(temp_dir) / "tasks.json"
            task_id = add_task("Keep me", db_path)

            with self.assertRaises(ValueError):
                edit_task(task_id, "   ", db_path)


if __name__ == "__main__":
    unittest.main()
