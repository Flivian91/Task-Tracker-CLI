# Task Tracker CLI

A clean, modular command-line interface (CLI) application built in Python to track and manage daily tasks. Built using only Python's standard library (`argparse`, `json`, `datetime`, `pathlib`) with a layered OOP architecture and local JSON persistence.

*(Inspired by the [roadmap.sh Task Tracker](https://roadmap.sh/projects/task-tracker) backend project.)*

## Features

- **Full Task Lifecycle:** Add, update, delete, and track tasks across three states (`todo`, `in-progress`, `done`).
- **Status Filtering:** View all tasks or filter lists by current status.
- **Persistent Storage:** Automatically creates and updates a local `tasks.json` file.
- **Clean Architecture:** Separates CLI parsing, business logic, domain models, and file storage.
- **Zero External Dependencies:** Runs purely on Python's standard library.

## Project Structure

```text
task-tracker/
├── exceptions.py     # Custom domain exceptions (TaskNotFoundError, InvalidTaskInputError, etc.)
├── models.py         # Task entity with input validation and serialization helpers
├── storage.py        # TaskRepository handling JSON reading/writing
├── services.py       # TaskManager orchestrating business rules and in-memory lookups
├── main.py            # argparse entry point mapping terminal commands to TaskManager
├── pyproject.toml    # Package configuration and console script entry point
└── README.md
```

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Flivian91/Task-Tracker-CLI.git
   cd task-tracker-cli
   ```

2. **Run command directly with:**
   ```bash
   python main.py <command>
   ```


## Usage

### Add a new task
```bash
python main.py add "Buy groceries"
# Output: Task added successfully (ID: 1)
```

### Update a task description
```bash
python main.py update 1 "Buy groceries and cook dinner"
# Output: Task 1 updated successfully.
```

### Delete a task
```bash
python main.py delete 1
# Accept with y/n to continue with delection.
```

### Change task status
```bash
python main.py mark-in-progress 1
# Output: Task 1 marked as in-progress.

python main.py mark-done 1
# Output: Task 1 marked as done.
```

### List tasks
```bash
# List all tasks
python main.py list-all

# List task not done
python main.py list-not-done

# Filter by status (todo, in_progress, done)
python main.py list todo
python main.py list in_progress
python main.py list done
```


## Data Model

Tasks are stored in `tasks.json` in the following format:

```json
[
    {
        "id": 1,
        "description": "Buy groceries",
        "status": "todo",
        "createdAt": "Wed Dec 30 17:20:18 2026",
        "updatedAt": "Wed Dec 30 17:20:18 2026"
    }
]
```

