import argparse
import sys
from exceptions import TaskError
from storage import TaskRepository
from services import TaskManager
def build_parser():
    parser = argparse.ArgumentParser(
        prog="task-cli",
        description="A simple task manager cli application.",
    )
    
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    # add <description>
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("description", type=str, help="Task description")
    
    # Update <id> <description>
    update_parser = subparsers.add_parser("update", help="Update an existing task")
    update_parser.add_argument("id", type=int, help="Task ID")
    update_parser.add_argument("description", type=str, help="New task description")
    
    # delete <id>
    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("id", type=int, help="Task ID")
    
    # marks-in-progress <id>
    progress_parser = subparsers.add_parser("mark-in-progress", help="Mark a task as in-progress")
    progress_parser.add_argument("id", type=int, help="Task ID")
    
    # mark-done <id>
    done_parser = subparsers.add_parser("mark-done", help="Mark a task as done")
    done_parser.add_argument("id", type=int, help="Task ID")
    
    # list-all-tasks
    subparsers.add_parser("list-all", help="list all tasks")
    
    # list-not-done
    subparsers.add_parser("list-not-done", help="List all task with status not done")
    
    list_parser = subparsers.add_parser("list", help="list tasks")
    list_parser.add_argument(
            "status",
            nargs="?",
            choices=["todo", "in_progress", "done"],
            help="Optional status filter",
        )
    return parser

def main():
    parser = build_parser()
    args = parser.parse_args()
    
    repository = TaskRepository("tasks.json")
    service = TaskManager(repository)
    
    try:
        
        if args.command == "add":
            task = service.add_task(args.description)
            print(f"Task added successfully (ID: {task.task_id})")
        
        elif args.command == "update":
            task = service.update_task(args.id, args.description)
            print(f"Task {task.task_id} updated successfully.")
        
        elif args.command == "delete":
            choice = str(
                input(f"Are you sure you want to delete (ID: {args.id}) y/n: ")
                ).lower()
            if choice not in ("y", "n"):
                raise ValueError("Enter Y or N.")
            
            elif choice == "y":
                service.delete_task(args.id)
                print("Task deleted successfully.")
                
            else:
                print("Task delete was unsuccessful.")
                sys.exit(0)
                
        elif args.command == "mark-in-progress":
            service.change_task_status(args.id, "in_progress")
            print(f"Task {args.id} marked as in-progress.")
        
        elif args.command == "mark-done":
            service.change_task_status(args.id, "done")
            print(f"Task {args.id} marked as done.")
        
        elif args.command == "list-all":
            tasks = service.list_all_tasks()
            if not tasks:
                print("No task found.")
                return
            
            for task in tasks:
                print(f"[{task.task_id}] {task.description} ({task.status})")

        elif args.command == "list-not-done":
            tasks = service.list_all_not_done_tasks()
            if not tasks:
                print("No task found.")
                return
            
            for task in tasks:
                print(f"[{task.task_id}] {task.description} ({task.status})")
                
        elif args.command == "list":
            tasks = service.list_by_status(args.status)
            if not tasks:
                print("No task found.")
                return
            
            for task in tasks:
                print(f"[{task.task_id}] {task.description} ({task.status})")
                
    except TaskError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
        
if __name__ == "__main__":
    main()