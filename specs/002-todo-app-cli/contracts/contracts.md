# Contracts for Todo In-Memory Python Console App

**Date**: 2026-01-06

## Overview
This document describes the interface contracts for the different operations in the Todo In-Memory Python Console App. Since this is a console application, these contracts define the expected input/output behavior.

## Core Operations

### 1. Add Task
**Method**: `add_task(title, description)`
**Input Parameters**:
- `title` (string): Task title, required, non-empty
- `description` (string): Task description, optional

**Expected Output**: 
- Success: Returns the created Task object with assigned ID and status 'Incomplete'
- Error: Raises ValueError if title is empty

**Console Interface**:
- User provides title and description via input prompts
- System confirms task creation with ID

### 2. View Tasks
**Method**: `view_tasks()`
**Input Parameters**: None

**Expected Output**:
- Returns a list of Task objects
- Each Task object includes ID, title, description, and status

**Console Interface**:
- Displays all tasks in a formatted list
- Shows ID, title, description, and completion status
- If no tasks exist, displays "No tasks found"

### 3. Update Task
**Method**: `update_task(task_id, new_title=None, new_description=None)`
**Input Parameters**:
- `task_id` (int): Unique identifier of the task to update
- `new_title` (string, optional): New task title
- `new_description` (string, optional): New task description

**Expected Output**:
- Success: Returns the updated Task object
- Error: Raises ValueError if task_id doesn't exist

**Console Interface**:
- Prompts user for task ID and new details
- Confirms update with user

### 4. Delete Task
**Method**: `delete_task(task_id)`
**Input Parameters**:
- `task_id` (int): Unique identifier of the task to delete

**Expected Output**:
- Success: Returns True if deletion successful
- Error: Raises ValueError if task_id doesn't exist

**Console Interface**:
- Prompts user for task ID
- Asks for confirmation before deletion
- Confirms deletion to user

### 5. Mark Complete/Incomplete
**Method**: `mark_task_status(task_id, status)`
**Input Parameters**:
- `task_id` (int): Unique identifier of the task
- `status` (bool): True for complete, False for incomplete

**Expected Output**:
- Success: Returns the updated Task object
- Error: Raises ValueError if task_id doesn't exist

**Console Interface**:
- Prompts user for task ID and desired status
- Confirms status change with user

## Error Handling Contracts

### Standard Error Responses
- **Invalid Task ID**: "Error: Task with ID [ID] not found"
- **Empty Title**: "Error: Task title cannot be empty"
- **General Error**: "Error: [specific error message]"

## Data Validation Contracts

### Task Creation Validation
- Title must be a non-empty string
- Title length must be less than 500 characters
- Description can be empty but cannot be None type

### Task Update Validation
- Task with given ID must exist
- If updating the title, it must not be empty
- Other fields can be updated independently

## Status Indicators
- Completed tasks: Displayed as "Complete" or with checkmark symbol
- Incomplete tasks: Displayed as "Incomplete" or with empty checkbox symbol

## In-Memory State Contract
- All operations affect in-memory data only
- Data is not persisted between sessions
- All data is lost when the application exits