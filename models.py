"""
models.py
---------
This module demonstrates Object-Oriented Programming (OOP) and Python typing.
We define a 'Task' class to represent individual tasks.

OOP Concepts shown here:
1. Class: A template/blueprint for creating objects (e.g., Task).
2. Object/Instance: An individual task created using the class template.
3. Attributes: Variables inside the class (e.g., id, title, description, completed, priority, created_at).
4. Methods: Functions defined inside a class that operate on the object's data (e.g., to_dict, from_dict).
5. Type Hints (Typing): Explicitly stating the expected data types of parameters and return values (e.g., title: str).
"""

from typing import Dict, Any
from datetime import datetime

class Task:
    # Constructor: A special method called when creating a new Task object
    # __init__ initializes the starting state (attributes) of the object.
    # Note the type annotations (e.g., 'task_id: int', 'title: str', etc.) which tell Python and tools what data types to expect.
    def __init__(
        self,
        task_id: int,
        title: str,
        description: str,
        completed: bool = False,
        priority: str = "Medium",
        created_at: str = None
    ) -> None:  # '-> None' indicates this method does not return a value
        self.id: int = task_id                  # Unique identifier for the task (still kept internally for data uniqueness)
        self.title: str = title                # Short title of the task
        self.description: str = description    # Detailed description of the task
        self.completed: bool = completed        # Status: True if task is finished, False otherwise
        self.priority: str = priority          # Priority levels: "High", "Medium", "Low"
        
        # If no creation time is provided, record the current system time
        if created_at is None:
            self.created_at: str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        else:
            self.created_at: str = created_at

    # A method to convert the Task object's attributes into a Python dictionary.
    # This is helpful for saving the data as JSON (file persistence).
    def to_dict(self) -> Dict[str, Any]:
        """
        Converts the Task object into a standard dictionary.
        Returns:
            Dict[str, Any]: A dictionary where keys are strings and values can be any type.
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
            "priority": self.priority,
            "created_at": self.created_at
        }

    # A Class Method: This is a method bound to the Class itself rather than the object instance.
    # We use '@classmethod' decorator to define it. It receives 'cls' (the class itself) as the first argument.
    # This is often used as an alternative constructor (e.g., creating a Task object from dictionary data).
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Task":
        """
        Creates a Task object instance from a dictionary.
        Args:
            data (Dict[str, Any]): Dictionary containing task details.
        Returns:
            Task: A new Task instance.
        """
        return cls(
            task_id=data["id"],
            title=data["title"],
            description=data["description"],
            completed=data.get("completed", False),
            priority=data.get("priority", "Medium"),
            created_at=data.get("created_at")
        )

    # Magic Method __str__: Defines how this object is represented as a string
    # (e.g., when you print(task) or convert it using str(task)).
    def __str__(self) -> str:
        status = "Done" if self.completed else "Pending"
        return f"[{status}] Task: {self.title} (Priority: {self.priority}, Created: {self.created_at})"
