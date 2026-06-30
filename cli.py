"""
cli.py
------
This module contains the CLI (Command Line Interface) logic.
It uses the 'rich' package (installed via pip) to create a beautiful,
interactive, and colorful user interface in the terminal.

Concepts shown here:
1. Third-party package imports (rich).
2. Control Flow: Infinite loops (while True) and conditional checks (if/elif/else).
3. Input validation: Prompting for strings and list matching.
4. CRUD operations: Create (Add), Read (List newest first), Update (Complete by Title), Delete (Remove by Title).
"""

from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt
from rich.align import Align

# Import storage operations and the Task class
import storage
from models import Task

# Create a Console instance from rich for beautiful printing
console = Console()

def display_welcome_banner() -> None:
    """Prints a beautiful title banner when the program starts."""
    banner_text = (
        "[bold cyan]*** SMART TASK MANAGER CLI ***[/bold cyan]\n"
        "[dim]An interactive CLI project demonstrating Python Basics, OOP, and Typing[/dim]"
    )
    # Renders a neat box panel around the text
    console.print(Panel(Align.center(banner_text), border_style="cyan"))

def display_menu() -> None:
    """Displays the interactive options menu to the user."""
    menu_text = (
        "[bold green]1.[/bold green] List all tasks (Newest First)\n"
        "[bold green]2.[/bold green] Add a new task\n"
        "[bold green]3.[/bold green] Mark a task as completed (By Title)\n"
        "[bold green]4.[/bold green] Delete a task (By Title)\n"
        "[bold green]5.[/bold green] Exit program"
    )
    console.print(Panel(menu_text, title="[bold yellow]Menu Options[/bold yellow]", border_style="yellow", expand=False))

def list_tasks() -> None:
    """
    Reads tasks from the JSON storage and renders them in a beautiful table.
    Demonstrates:
      - Slicing syntax: tasks[::-1] reverses the list so the recently added task shows up at the top.
    """
    tasks = storage.load_tasks()

    if not tasks:
        console.print("[yellow][!] No tasks found. Add a task to get started![/yellow]\n")
        return

    # Create a Rich Table with custom column headers and styling
    table = Table(title="Current Task List (Recently Added First)", border_style="cyan", header_style="bold magenta")
    table.add_column("ID", justify="center", style="bold white")
    table.add_column("Title", style="bold green")
    table.add_column("Description", style="white")
    table.add_column("Priority", justify="center")
    table.add_column("Status", justify="center")
    table.add_column("Created At", justify="center", style="dim white")

    # Iterate through the list of task objects in REVERSE order (newest first).
    # tasks[::-1] creates a reversed copy of the list.
    for task in tasks[::-1]:
        # Determine priority text colors dynamically
        if task.priority.lower() == "high":
            priority_colored = "[bold red]High[/bold red]"
        elif task.priority.lower() == "medium":
            priority_colored = "[bold yellow]Medium[/bold yellow]"
        else:
            priority_colored = "[bold green]Low[/bold green]"

        # Determine status text
        status_text = "[bold green]Done[/bold green]" if task.completed else "[bold red]Pending[/bold red]"

        # Add a row to our table
        table.add_row(
            str(task.id),
            task.title,
            task.description,
            priority_colored,
            status_text,
            task.created_at
        )

    # Print the table to the console
    console.print(table)
    console.print()  # Add an empty line for clean spacing

def add_task() -> None:
    """Guides the user through creating a new task and saves it."""
    console.print("[bold cyan][+] Add a New Task[/bold cyan]")
    
    # 1. Ask for title. Prompt.ask ensures the user doesn't submit an empty string by default.
    title = Prompt.ask("Enter task title").strip()
    if not title:
        console.print("[red][X] Error: Task title cannot be empty.[/red]\n")
        return

    # Load existing tasks to check if title already exists
    tasks = storage.load_tasks()
    
    # Validation: prevent exact duplicate task titles to make searching by title reliable
    if any(task.title.lower() == title.lower() for task in tasks):
        console.print(f"[red][X] Error: A task with the title '{title}' already exists.[/red]\n")
        return

    # 2. Ask for description.
    description = Prompt.ask("Enter task description (optional)", default="No description provided").strip()

    # 3. Ask for priority, listing choices so the input is automatically validated.
    priority = Prompt.ask("Select priority", choices=["Low", "Medium", "High"], default="Medium")

    # Calculate unique ID (kept internally)
    new_id = max([task.id for task in tasks]) + 1 if tasks else 1

    # OOP IN ACTION: Create a new instance of the Task class
    new_task = Task(
        task_id=new_id,
        title=title,
        description=description,
        completed=False,
        priority=priority
    )

    # Add the new task object to our list
    tasks.append(new_task)

    # Save the updated list to our storage
    if storage.save_tasks(tasks):
        console.print(f"[green][V] Success: Task '{title}' added successfully![/green]\n")
    else:
        console.print("[red][X] Error: Failed to save the task. Please try again.[/red]\n")

def mark_task_completed() -> None:
    """Asks for a task Title and updates its status to completed."""
    console.print("[bold cyan][V] Mark Task Completed[/bold cyan]")
    tasks = storage.load_tasks()

    if not tasks:
        console.print("[yellow][!] No tasks available to complete.[/yellow]\n")
        return

    # Prompt the user for the task title (case-insensitive check)
    task_title = Prompt.ask("Enter the Title of the task to mark completed").strip()

    # Search for the task with the matching title
    found_task = None
    for task in tasks:
        if task.title.lower() == task_title.lower():
            found_task = task
            break

    if found_task:
        # Check if it was already completed
        if found_task.completed:
            console.print(f"[yellow][!] Task '{found_task.title}' is already completed.[/yellow]\n")
        else:
            found_task.completed = True
            if storage.save_tasks(tasks):
                console.print(f"[green][V] Success: Task '{found_task.title}' has been marked as completed![/green]\n")
            else:
                console.print("[red][X] Error: Failed to save updates.[/red]\n")
    else:
        console.print(f"[red][X] Error: Task with Title '{task_title}' not found.[/red]\n")

def delete_task() -> None:
    """Asks for a task Title and deletes it from storage."""
    console.print("[bold red][-] Delete a Task[/bold red]")
    tasks = storage.load_tasks()

    if not tasks:
        console.print("[yellow][!] No tasks available to delete.[/yellow]\n")
        return

    # Prompt the user for the task title to delete (case-insensitive check)
    task_title = Prompt.ask("Enter the Title of the task to delete").strip()

    # Check if the task exists
    task_to_delete = None
    for task in tasks:
        if task.title.lower() == task_title.lower():
            task_to_delete = task
            break

    if task_to_delete:
        # Use a list comprehension to filter out the task to be deleted by title.
        updated_tasks = [task for task in tasks if task.title.lower() != task_title.lower()]
        
        if storage.save_tasks(updated_tasks):
            console.print(f"[green][V] Success: Task '{task_to_delete.title}' has been deleted![/green]\n")
        else:
            console.print("[red][X] Error: Failed to save changes.[/red]\n")
    else:
        console.print(f"[red][X] Error: Task with Title '{task_title}' not found.[/red]\n")

def start_cli() -> None:
    """The main run loop of our CLI application."""
    display_welcome_banner()
    
    # Infinite loop to keep the program running until the user chooses to exit
    while True:
        display_menu()
        
        # Ask the user for their choice, validating that it is one of the valid options.
        choice = Prompt.ask("Select an option (1-5)", choices=["1", "2", "3", "4", "5"])
        console.print() # Print empty line for layout spacing

        # Use if-elif-else statements to execute the selected operation
        if choice == "1":
            list_tasks()
        elif choice == "2":
            add_task()
        elif choice == "3":
            mark_task_completed()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            console.print("[bold cyan]Goodbye! Thank you for using the Smart Task Manager CLI.[/bold cyan]")
            break  # Exits the loop, which will end the program
