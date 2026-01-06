---
id: 1
title: Create Todo App Constitution
stage: constitution
date: 2026-01-06
surface: agent
model: gpt-4o
feature: none
branch: main
user: hp
command: /sp.constitution
labels: ["constitution", "todo-app", "spec-driven-development"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

Create a Constitution file (constitution.md) for a Phase I Hackathon project. Project Details:
- Name: Todo In-Memory Python Console App
- Hackathon: Hackathon II – Spec-Driven Development
- Phase: I – Basic Level Functionality
- Objective: Build a command-line todo application that stores tasks in memory. 
- Technology: Python 3.13+, UV, Claude Code, Spec-Kit Plus
- Windows users: Use WSL 2 + Ubuntu 22.04

Requirements:
1. Implement all 5 basic features:
   - Add Task (title + description)
   - View Tasks (show status: complete/incomplete)
   - Update Task (title and/or description)
   - Delete Task (by ID)
   - Mark Task Complete/Incomplete
2. Use spec-driven development with Claude Code and Spec-Kit Plus.
3. Follow clean code principles and proper Python project structure.

Project Structure to Include:
- /src → Python source code
- /specs_history → Specification files for all features
- README.md → Setup instructions
- CLAUDE.md → Instructions for Claude Code
- constitution.md → This Constitution file

Additional Notes:
- Include WSL 2 setup instructions for Windows users
- Include coding principles (clear naming, modular code, class-based structure, console menu, in-memory storage)
- Include spec-driven development notes (Given/When/Then format for spec files)

## Response snapshot

# Todo In-Memory Python Console App Constitution

## Core Principles

### I. Spec-Driven Development
All features must be specified using Given/When/Then format before implementation begins. Every functionality should be clearly defined in spec files before any code is written, ensuring requirements are well-understood and testable.

### II. Python Console Application
The application must operate as a command-line interface (CLI) tool using Python 3.13+. The interface should provide clear menu options and follow text-in, text-out principles. The application stores all data in-memory only and does not persist data to disk.

### III. Clean Code Principles
Code must follow clean code principles, including clear naming conventions, modular code structure, and class-based organization. Each function and class must have clear responsibilities, and code should be easily readable and maintainable.

### IV. Test-First Approach
All code must be developed using a test-first approach. Unit tests must be written before implementing functionality. Code should be designed with testability in mind from the beginning.

### V. Windows Development Environment
For Windows users, the project must be configured to work with WSL 2 + Ubuntu 22.04. All development tools and dependencies should be compatible with this environment. Installation and setup instructions must be provided for Windows users.

### VI. Hackathon Project Guidelines
As a Phase I Hackathon project for "Hackathon II – Spec-Driven Development", all 5 basic features must be implemented: Add Task (title + description), View Tasks (show status: complete/incomplete), Update Task (title and/or description), Delete Task (by ID), and Mark Task Complete/Incomplete.

## Technology Stack
- Python 3.13+ for application development
- UV for package management
- Claude Code for development assistance
- Spec-Kit Plus for specification management
- Git for version control
- WSL 2 + Ubuntu 22.04 for Windows development environment

## Development Workflow
- All new functionality requires a spec file with testable acceptance criteria
- Feature development must follow these steps: Spec → Tests → Implementation → Refactor
- Code review is mandatory for all pull requests
- All tests must pass before merging
- Branch naming convention: feature/{feature-name} or bug/{issue-description}
- Commits should follow conventional commit format

## Requirements for Todo Application Core Features
1. Add Task: Must accept title and description inputs
2. View Tasks: Must display all tasks with their complete/incomplete status
3. Update Task: Must allow modification of title and/or description
4. Delete Task: Must remove task by its unique ID
5. Mark Task Complete/Incomplete: Must toggle task status

## Governance
This constitution guides all development decisions for the Todo In-Memory Python Console App project. All project participants must adhere to these principles. Any changes to this constitution must be documented with a new version number and amendment date. All code reviews and project decisions must verify compliance with these principles.

**Version**: 1.0.0 | **Ratified**: 2026-01-06 | **Last Amended**: 2026-01-06

## Outcome

- ✅ Impact: Created project constitution that defines principles and guidelines for Todo In-Memory Python Console App
- 🧪 Tests: No tests required for this task
- 📁 Files: Updated .specify/memory/constitution.md with project-specific constitution
- 🔁 Next prompts: Build feature specifications based on the updated constitution
- 🧠 Reflection: Constitution now properly defines the core principles and requirements for the hackathon project

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Not applicable
- Prompt variant (if applicable): Not applicable
- Next experiment (smallest change to try): Implement the first feature based on the constitution and spec-driven development principles