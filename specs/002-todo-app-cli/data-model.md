# Data Model for Todo In-Memory Python Console App

**Date**: 2026-01-06

## Overview
This document describes the data model for the in-memory todo application, including entities, their attributes, relationships, and validation rules.

## Core Entities

### Task
The primary entity representing a todo item.

**Attributes**:
- `id` (int): Unique identifier, auto-incremented integer
- `title` (str): Task title, required field, non-empty
- `description` (str): Task description, optional field (can be empty)
- `completed` (bool): Status indicator, default False

**Validation Rules**:
- `id` must be unique across all tasks
- `title` must not be empty/None
- `completed` must be boolean type

**State Transitions**:
- `completed` can transition from False to True (incomplete → complete)
- `completed` can transition from True to False (complete → incomplete)

**Relationships**:
- Belongs to a single `TodoList` (many-to-one relationship)

### TodoList
Container for managing multiple tasks in memory.

**Attributes**:
- `tasks` (list): List of Task objects
- `next_id` (int): Counter for generating unique IDs

**Validation Rules**:
- All tasks must have unique IDs
- No duplicate tasks allowed

**Operations**:
- Add task
- Remove task by ID
- Update task details
- Mark task complete/incomplete
- List all tasks

## Data Flow

### Task Creation
1. User provides title and description
2. System validates title is not empty
3. System assigns next available ID
4. Task object is created with `completed` = False
5. Task is added to TodoList

### Task Update
1. User specifies task ID and new details
2. System validates task exists
3. System updates specified fields
4. Task remains in TodoList

### Task Deletion
1. User specifies task ID
2. System validates task exists
3. System removes task from TodoList
4. Task object is destroyed

### Status Change
1. User specifies task ID and target status
2. System validates task exists
3. System updates `completed` field
4. Task remains in TodoList