# tests/test_todo.py
import unittest
import os
import json
from src.models import Task
from src.storage import TaskStorage

class TestTaskModel(unittest.TestCase):
    def test_create_task(self):
        task = Task(title="Test Task", description="Desc")
        self.assertEqual(task.title, "Test Task")
        self.assertFalse(task.completed)

    def test_to_dict(self):
        task = Task(title="Test")
        data = task.to_dict()
        self.assertIn("title", data)
        self.assertEqual(data["title"], "Test")

class TestStorage(unittest.TestCase):
    def setUp(self):
        self.test_db = "test_tasks.json"
        self.storage = TaskStorage(db_path=self.test_db)
        # Очистка перед тестом
        if os.path.exists(self.test_db):
            os.remove(self.test_db)

    def tearDown(self):
        if os.path.exists(self.test_db):
            os.remove(self.test_db)

    def test_add_and_load(self):
        task = Task(title="Buy milk")
        self.storage.add_task(task)
        tasks = self.storage.load_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].title, "Buy milk")

    def test_toggle_status(self):
        task = Task(title="Read book")
        self.storage.add_task(task)
        tasks = self.storage.load_tasks()
        task_id = tasks[0].id
        
        self.storage.toggle_task(task_id)
        tasks = self.storage.load_tasks()
        self.assertTrue(tasks[0].completed)

if __name__ == '__main__':
    unittest.main()