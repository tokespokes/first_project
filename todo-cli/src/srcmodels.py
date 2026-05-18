# src/models.py
import json
from datetime import datetime

class Task:
    def __init__(self, title: str, description: str = "", completed: bool = False, created_at: str = None):
        self.id = None # ID будет назначаться при сохранении
        self.title = title
        self.description = description
        self.completed = completed
        self.created_at = created_at or datetime.now().isoformat()

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
            "created_at": self.created_at
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Task':
        task = cls(
            title=data["title"],
            description=data.get("description", ""),
            completed=data.get("completed", False),
            created_at=data.get("created_at")
        )
        task.id = data.get("id")
        return task

    def __str__(self):
        status = "✅" if self.completed else "❌"
        return f"[{self.id}] {status} {self.title}"