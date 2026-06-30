# 🚀 Internship Day 1 & Day 2: Python & Git Foundations

Welcome to your internship! This guide and codebase are designed to help you easily complete the **Focus Deliverables for Days 1 and 2**. 

We have built a **Smart Task Manager CLI** that showcases all the core concepts you need to learn. By reading this guide and exploring the comments in the code, you will understand:
1. **Virtual Environments (`virtualenv`)** — Keeping projects isolated.
2. **Package Management (`pip`)** — Managing third-party libraries.
3. **Python Basics & Typing** — Writing clean, typed, error-resistant code.
4. **Object-Oriented Programming (OOP)** — Modeling data with classes.
5. **Git & GitHub** — Versioning and sharing your work.

---

## 📅 Day 1: Local Environment & Python Concepts

On your first day, your focus is setting up your local environment and understanding the code structure.

### 1. Virtual Environments (`virtualenv`)
> [!NOTE]
> **What is a Virtual Environment?**  
> Think of a virtual environment (`venv`) as a private, isolated container for your project. If you have two projects—one needing version 1.0 of a library, and another needing version 2.0—a virtual environment keeps them separate so they don't conflict with each other or your system's global Python settings.

#### Step-by-Step setup:
1. **Open PowerShell or CMD** in your project directory (`d:\GitHub\MyTasks`).
2. **Create the virtual environment** named `.venv` by running:
   ```powershell
   python -m venv .venv
   ```
3. **Activate the environment**:
   * **Windows (PowerShell)**:
     ```powershell
     .venv\Scripts\Activate.ps1
     ```
     > [!TIP]
     > If you get an execution policy error on Windows, run this first:  
     > `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process`
   * **Windows (CMD)**:
     ```cmd
     .venv\Scripts\activate.bat
     ```
   * **macOS/Linux**:
     ```bash
     source .venv/bin/activate
     ```
   *(When activated, you will see `(.venv)` displayed at the beginning of your command prompt line.)*
4. **Deactivate** when done with work:
   ```bash
   deactivate
   ```

---

### 2. Package Management (`pip` and `requirements.txt`)
> [!NOTE]
> **What is Package Management?**  
> Python has a massive community that writes helper libraries (packages). `pip` is Python's package installer. A `requirements.txt` file is a checklist of all external libraries your project needs to run.

We use the library called **`rich`** to print beautiful formatted text, panels, and tables to the console.

#### Step-by-Step commands:
1. Make sure your virtual environment is **activated**.
2. **Install the dependencies** listed in `requirements.txt`:
   ```bash
   pip install -r requirements.txt
   ```
3. **Save new packages** to your requirements file if you install something new:
   ```bash
   pip freeze > requirements.txt
   ```

---

### 3. Deep Dive into the Code
Open the project files in your editor (e.g., VS Code or Cursor) and read the comments. Here is an overview of what each file does:

| File Name | Purpose | What you will learn |
| :--- | :--- | :--- |
| **`models.py`** | Defines what a "Task" is | **OOP & Typing**: Classes, attributes, constructor (`__init__`), instance methods, class methods, and type declarations (e.g. `title: str`, `created_at: str`). |
| **`storage.py`** | Handles reading and writing data to `tasks.json` | **Basics & Errors**: File I/O, converting objects to dicts, List Comprehensions, and `try-except` blocks for error safety. |
| **`cli.py`** | Displays menus, tables, and handles inputs | **Control Flow & Packages**: Infinite loops (`while True`), conditional logic (`if/elif/else`), utilizing the third-party `rich` package, and reversing lists using slice `[::-1]`. |
| **`main.py`** | The entry point to start the application | **Main Block**: The `if __name__ == "__main__":` entry pattern, and handling graceful exits (Ctrl+C). |

#### Core OOP Vocabulary to Memorize:
* **Class**: The blueprint. E.g., The `Task` class defines that every task has a title, description, priority, status, and created time.
* **Object / Instance**: The actual item created using the blueprint. E.g., `Task(1, "Learn Git", ...)` is a Task object.
* **Constructor (`__init__`)**: The initialization function that runs automatically when you create a new object.
* **Typing / Type Hints**: Specifying data types (e.g., `title: str`). It helps editors show warnings if you pass a number where a string is expected, preventing bugs before running the code.

---

### 4. Running the Application
To start the Task Manager CLI, execute this command in your terminal:
```bash
python main.py
```
**Try these actions in the CLI:**
1. Select Option **2** to add a task. Enter a title, description, and select a priority.
2. Select Option **1** to view the task list in a beautiful colored table. **Notice that your newest, recently added tasks are displayed at the very top of the table** with a "Created At" timestamp!
3. Select Option **3** to complete the task by entering its **Title** (no ID needed, case-insensitive!).
4. Select Option **4** to delete the task by entering its **Title**.
5. Select Option **5** to exit.
6. Open the automatically created `tasks.json` file in your folder to see how your tasks are saved!

---

## 📅 Day 2: Git & GitHub Integration

On your second day, you will learn how to save version history of your code using Git, and upload it to a public GitHub repository.

> [!NOTE]
> **What is Git vs. GitHub?**  
> * **Git** is a command-line tool that tracks changes to your files locally. It keeps a history of your changes so you can roll back if you make a mistake.
> * **GitHub** is a cloud service where you host your local Git repositories online to share them with others and collaborate.

### Step-by-Step Git Commands:

1. **Initialize Git in your project folder**:
   ```bash
   git init
   ```
   *(This creates a hidden `.git` folder that tracks your work.)*

2. **Create a `.gitignore` file**:
   We do **not** want to upload our virtual environment files (`.venv/`) or temporary save files (`tasks.json`) to GitHub because they are local to our machine.
   Create a file named `.gitignore` and add the following lines:
   ```text
   .venv/
   __pycache__/
   tasks.json
   .DS_Store
   ```

3. **Stage your files**:
   Tell Git which files you want to save:
   ```bash
   git add .
   ```

4. **Commit your changes**:
   Save a snapshot of your files with a descriptive message:
   ```bash
   git commit -m "Initial commit: Complete CLI Task Manager with OOP and Typing"
   ```

5. **Publish to GitHub**:
   * Go to [github.com](https://github.com) and log in.
   * Click the **New** button to create a new repository.
   * Name your repository (e.g., `internship-cli-task-manager`).
   * **Do not** initialize it with a README, gitignore, or license (since we already created them).
   * Click **Create repository**.
   * Copy the commands under the heading **"...or push an existing repository from the command line"**. They will look like this:
     ```bash
     # 1. Rename the default branch to 'main'
     git branch -M main
     
     # 2. Link your local project to GitHub (Replace with your actual URL)
     git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
     
     # 3. Upload your code to GitHub
     git push -u origin main
     ```

6. **Check status anytime**:
   To see which files have been modified or aren't tracked yet:
   ```bash
   git status
   ```

7. **See commit history**:
   ```bash
   git log --oneline
   ```

---

## 💡 Quick Self-Test for Interns (Interview Prep)
At the end of Day 2, make sure you can answer these questions:
1. Why do we create a virtual environment (`.venv`) for every new project?
2. What is the difference between a Class and an Object?
3. How do you prevent a program from crashing when reading a missing file? *(Answer: Using try-except blocks).*
4. What is the purpose of the `.gitignore` file?
5. What does the command `git push` do?

You are now fully set up with professional coding standards. Good luck with your internship! 🚀
