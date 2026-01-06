class Task:
    """
    Represents a todo item with attributes: ID, title, description, and status.
    """
    def __init__(self, task_id, title, description):
        self.id = task_id
        self.title = title
        self.description = description
        self.completed = False  # Default to incomplete

    def __str__(self):
        status = "Complete" if self.completed else "Incomplete"
        return f"ID: {self.id} | Title: {self.title} | Description: {self.description} | Status: {status}"


class TodoApp:
    """
    Container for managing multiple tasks in memory.
    """
    def __init__(self):
        self.tasks = []  # List of Task objects
        self.next_id = 1  # Counter for generating unique IDs

    def add_task(self, title, description):
        """
        Add a new task with the given title and description.
        """
        task = Task(self.next_id, title, description)
        self.tasks.append(task)
        self.next_id += 1
        return task

    def view_tasks(self):
        """
        Return all tasks in the list.
        """
        return self.tasks

    def find_task_by_id(self, task_id):
        """
        Find a task by its ID.
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id, new_title=None, new_description=None):
        """
        Update a task's title or description by its ID.
        """
        task = self.find_task_by_id(task_id)
        if task:
            if new_title is not None and new_title.strip():
                task.title = new_title
            if new_description is not None:
                task.description = new_description
            return task
        return None

    def delete_task(self, task_id):
        """
        Delete a task by its ID.
        """
        task = self.find_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            return True
        return False

    def mark_task_complete(self, task_id):
        """
        Mark a task as complete by its ID.
        """
        task = self.find_task_by_id(task_id)
        if task:
            task.completed = True
            return task
        return None

    def mark_task_incomplete(self, task_id):
        """
        Mark a task as incomplete by its ID.
        """
        task = self.find_task_by_id(task_id)
        if task:
            task.completed = False
            return task
        return None


def validate_title(title):
    """
    Validate that the task title is not empty.
    """
    return title and title.strip() != ""


def display_menu():
    """
    Display the main menu options.
    """
    print("\n--- Todo App Menu ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete")
    print("6. Mark Task Incomplete")
    print("7. Exit")
    print("---------------------")


def get_user_choice():
    """
    Get and validate user menu choice.
    """
    try:
        choice = int(input("Enter your choice (1-7): "))
        return choice
    except ValueError:
        print("Invalid input. Please enter a number between 1 and 7.")
        return None


def main():
    """
    Main application loop.
    """
    app = TodoApp()
    
    while True:
        display_menu()
        choice = get_user_choice()
        
        if choice == 1:
            # Add Task
            title = input("Enter task title: ").strip()
            if not validate_title(title):
                print("Error: Task title cannot be empty.")
                continue
            
            description = input("Enter task description: ").strip()
            task = app.add_task(title, description)
            print(f"Task added successfully with ID: {task.id}")
        
        elif choice == 2:
            # View Tasks
            tasks = app.view_tasks()
            if not tasks:
                print("No tasks found.")
            else:
                print("\n--- Task List ---")
                for task in tasks:
                    print(task)
                print("---------------")
        
        elif choice == 3:
            # Update Task
            try:
                task_id = int(input("Enter task ID to update: "))
                task = app.find_task_by_id(task_id)
                if not task:
                    print(f"Error: Task with ID {task_id} not found.")
                    continue
                
                new_title = input(f"Enter new title (current: {task.title}) [Press Enter to keep current]: ").strip()
                new_description = input(f"Enter new description (current: {task.description}) [Press Enter to keep current]: ").strip()
                
                # Use None if user presses Enter without typing anything to keep current value
                updated_task = app.update_task(
                    task_id, 
                    new_title if new_title else None,
                    new_description if new_description else None
                )
                if updated_task:
                    print("Task updated successfully!")
                else:
                    print("Error updating task.")
            except ValueError:
                print("Invalid input. Please enter a valid task ID.")
        
        elif choice == 4:
            # Delete Task
            try:
                task_id = int(input("Enter task ID to delete: "))
                if app.delete_task(task_id):
                    print("Task deleted successfully!")
                else:
                    print(f"Error: Task with ID {task_id} not found.")
            except ValueError:
                print("Invalid input. Please enter a valid task ID.")
        
        elif choice == 5:
            # Mark Task Complete
            try:
                task_id = int(input("Enter task ID to mark as complete: "))
                task = app.mark_task_complete(task_id)
                if task:
                    print("Task marked as complete!")
                else:
                    print(f"Error: Task with ID {task_id} not found.")
            except ValueError:
                print("Invalid input. Please enter a valid task ID.")
        
        elif choice == 6:
            # Mark Task Incomplete
            try:
                task_id = int(input("Enter task ID to mark as incomplete: "))
                task = app.mark_task_incomplete(task_id)
                if task:
                    print("Task marked as incomplete!")
                else:
                    print(f"Error: Task with ID {task_id} not found.")
            except ValueError:
                print("Invalid input. Please enter a valid task ID.")
        
        elif choice == 7:
            # Exit
            print("Exiting the application. Goodbye!")
            break
        
        else:
            print("Invalid choice. Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()