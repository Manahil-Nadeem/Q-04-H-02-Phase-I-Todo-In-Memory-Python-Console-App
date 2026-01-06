<!--
Sync Impact Report:
- Version change: 0.1.0 → 1.0.0
- Modified principles:
  - PRINCIPLE_1_NAME → I. Spec-Driven Development
  - PRINCIPLE_2_NAME → II. Python Console Application
  - PRINCIPLE_3_NAME → III. Clean Code Principles
  - PRINCIPLE_4_NAME → IV. Test-First Approach
  - PRINCIPLE_5_NAME → V. Windows Development Environment
  - PRINCIPLE_6_NAME → VI. Hackathon Project Guidelines
- Added sections: None
- Removed sections: None
- Templates requiring updates:
  - .specify/templates/plan-template.md ✅ updated
  - .specify/templates/spec-template.md ✅ updated
  - .specify/templates/tasks-template.md ✅ updated
  - .specify/templates/commands/*.md ⚠ pending
  - README.md ⚠ pending
- Follow-up TODOs: None
-->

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
