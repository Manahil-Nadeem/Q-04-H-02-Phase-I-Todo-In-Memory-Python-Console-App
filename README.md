# Todo In-Memory Python Console App

A simple command-line todo application that stores tasks in memory.

## Features

- Add tasks with title and description
- View all tasks with their status (Complete/Incomplete)
- Update task details (title and/or description)
- Delete tasks by ID
- Mark tasks as complete or incomplete
- All data stored in-memory only (non-persistent)

## Prerequisites

- Python 3.13+ installed
- Windows users: WSL 2 with Ubuntu 22.04 recommended

## Setup and Installation

1. Clone or download this repository
2. Ensure you have Python 3.13+ installed:
   ```bash
   python --version
   ```
3. No additional dependencies needed (uses only built-in Python libraries)

## Running the Application

1. Navigate to the project directory
2. Run the application:
   ```bash
   python src/main.py
   ```

## Using the Application

Once the application starts, you'll see a menu with the following options:

1. **Add Task**: Enter a title and description for a new task
2. **View Tasks**: See all tasks with their status (Complete/Incomplete)
3. **Update Task**: Modify an existing task by its ID
4. **Delete Task**: Remove a task by its ID
5. **Mark Task Complete**: Toggle a task's status to complete
6. **Mark Task Incomplete**: Toggle a task's status to incomplete
7. **Exit**: Quit the application

### Adding a Task
1. Select option 1 from the menu
2. Enter the task title when prompted
3. Enter the task description when prompted
4. The task will be added with "Incomplete" status

### Viewing Tasks
1. Select option 2 from the menu
2. All tasks will be displayed with their ID, title, description, and status

### Updating a Task
1. Select option 3 from the menu
2. Enter the task ID when prompted
3. Enter the new title and/or description when prompted
4. The task will be updated in the list

### Deleting a Task
1. Select option 4 from the menu
2. Enter the task ID when prompted
3. The task will be removed from the list

### Marking Complete/Incomplete
1. Select option 5 or 6 from the menu depending on the desired status
2. Enter the task ID when prompted
3. The task status will be updated

### Exiting
Select option 7 from the menu to exit the application. Note that tasks are not saved between sessions as this is an in-memory application.

## Architecture

The application consists of:
- `Task` class: Represents individual tasks with CRUD operations
- `TodoApp` class: Manages in-memory task storage and operations
- CLI menu: Handles user input/output and menu navigation

## Development

- The main application code is in `src/main.py`
- Tests can be added to the `tests/` directory
- Specifications are in the `specs_history/` directory