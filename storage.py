"""
storage.py
----------
This module handles saving and loading tasks from a JSON file.
It demonstrates:
1. File Handling (reading and writing files).
2. Exception Handling (try-except blocks to prevent program crashes when errors occur).
3. List Comprehensions (a clean, Pythonic way to construct lists).
4. Python typing for complex structures.
"""

import json
import os
from typing import List, Optional
# Import our Task class from models.py
from models import Task

# Define the file name where tasks will be saved
DATA_FILE = "tasks.json"

def load_tasks() -> List[Task]:
    """
    Loads tasks from the JSON file and returns a list of Task objects.
    If the file does not exist or is corrupted, it returns an empty list.
    """
    # 1. Check if the file exists. If not, return an empty list immediately.
    if not os.path.exists(DATA_FILE):
        return []

    # 2. Exception Handling (try...except):
    # This prevents the app from crashing if tasks.json contains invalid JSON or cannot be read.
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            # json.load reads file content and parses it into standard Python lists/dicts
            data_list = json.load(file)
            
            # Use a List Comprehension to convert dictionaries back into Task objects.
            # This is equivalent to:
            # tasks = []
            # for item in data_list:
            #     tasks.append(Task.from_dict(item))
            tasks = [Task.from_dict(item) for item in data_list]
            return tasks

    except json.JSONDecodeError:
        # Occurs if the file contains invalid/corrupt JSON.
        print("[Warning] tasks.json is corrupted. Starting with an empty task list.")
        return []
    except IOError as e:
        # Occurs if there are file permission issues or other input/output errors.
        print(f"[Error] Failed to read tasks.json: {e}")
        return []

def save_tasks(tasks: List[Task]) -> bool:
    """
    Saves the list of Task objects to the JSON file.
    Args:
        tasks (List[Task]): A list containing Task objects.
    Returns:
        bool: True if saving succeeded, False otherwise.
    """
    try:
        # Convert the list of Task objects into a list of dictionaries (which JSON can serialize).
        # We use a list comprehension and call the .to_dict() method we wrote on the Task class.
        serialized_tasks = [task.to_dict() for task in tasks]

        # Open the file in write mode ('w'). 'with' automatically closes the file for us when done.
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            # json.dump converts our list of dictionaries into a formatted JSON string in the file.
            # indent=4 makes the file human-readable.
            json.dump(serialized_tasks, file, indent=4)
        return True

    except IOError as e:
        print(f"[Error] Failed to write tasks to {DATA_FILE}: {e}")
        return False
