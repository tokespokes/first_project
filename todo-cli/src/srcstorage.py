# src/storage.py
import json
import os
from typing import List
from .models import Task

DEFAULT_DB_PATH = "tasks.json"

class TaskStorage:
    def __init__(self, db_path: str = DEFAULT_DB_PATH):
        self.db_path = db_path

    def load_tasks(self) -> List[Task]:
        if not os.path.exists(self.db_path):
            return []
        
        with open(self.db_path, 'r', encoding='utf-8') as f:
            try:
                data = json.load(f)
                return [Task.from_dict(item) for item in data]
            except json.JSONDecodeError:
                return []

    def save_tasks(self, tasks: List[Task]):
        # Присваиваем ID перед сохранением, если их нет
        for i, task in enumerate(tasks, 1):
            if task.id is None:
                task.id = i
        
        data = [task.to_dict() for task in tasks]
        with open(self.db_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

    def add_task(self, task: Task):
        tasks = self.load_tasks()
        tasks.append(task)
        self.save_tasks(tasks)

    def remove_task(self, task_id: int):
        tasks = self.load_tasks()
        new_tasks = [t for t in tasks if t.id != task_id]
        if len(new_tasks) == len(tasks):
            raise ValueError(f"Задача с ID {task_id} не найдена")
        self.save_tasks(new_tasks)

    def toggle_task(self, task_id: int):
        tasks = self.load_tasks()
        for task in tasks:
            if task.id == task_id:
                task.completed = not task.completed
                self.save_tasks(tasks)
                return
        raise ValueError(f"Задача с ID {task_id} не найдена")