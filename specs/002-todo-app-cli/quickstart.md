# Quickstart Guide for Todo In-Memory Python Console App

**Date**: 2026-01-06

## Overview
This guide provides instructions for setting up and running the Todo In-Memory Python Console App.

## Prerequisites
- Python 3.13+ installed
- Windows users: WSL 2 with Ubuntu 22.04 recommended

## Installation
1. Clone or download the repository
2. Navigate to the project directory
3. Ensure you have Python 3.13+ installed:
   ```bash
   python --version
   ```
4. No additional dependencies needed (uses only built-in Python libraries)

## Running the Application
1. Navigate to the `src` directory:
   ```bash
   cd src
   ```
2. Run the application:
   ```bash
   python main.py
   ```

## Using the Application
Once the application starts, you'll see a menu with the following options:

1. **Add Task**: Enter a title and description for a new task
2. **View Tasks**: See all tasks with their status (Complete/Incomplete)
3. **Update Task**: Modify an existing task by its ID
4. **Delete Task**: Remove a task by its ID
5. **Mark Complete/Incomplete**: Toggle the status of a task
6. **Exit**: Quit the application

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
3. Confirm the deletion if prompted
4. The task will be removed from the list

### Marking Complete/Incomplete
1. Select option 5 from the menu
2. Enter the task ID when prompted
3. Enter "complete" or "incomplete" to set the status
4. The task status will be updated

### Exiting
Select option 6 from the menu to exit the application. Note that tasks are not saved between sessions as this is an in-memory application.

## Troubleshooting
- If you get a "command not found" error, ensure Python is installed and in your PATH
- If the application crashes, check that you're running Python 3.13+
- For Windows users experiencing issues, ensure WSL 2 is properly configured

## Development
- The main application code is in `src/main.py`
- Tests can be added to the `tests/` directory
- Specifications are in the `specs_history/` directory