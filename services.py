from copy import deepcopy
from storage import TaskRepository
from models import Task

class TaskManager:
    def __init__(self, repository: TaskRepository):
        self.repository = repository
        self.__tasks = {
            task.task_id: task for task in self.repository.load_all_tasks()
            }
        
    @property
    def tasks(self):
        return deepcopy(self.__tasks)
    
    def _generate_next_id(self):
        if not self.tasks:
            return 1
        
        else:
            return max(self.tasks.keys()) + 1
    
    def add_task(self, description):
        new_id = self._generate_next_id()
        
        task = Task(new_id, description)
        
        self.__tasks[task.task_id] = task
        
        self.repository.save_tasks(list(self.tasks.values()))
        
        return task
    
    def update_task(self, task_id, description):
        if type(task_id) is not int:
            raise TypeError("Task ID must be an integer.")
        
        if task_id not in self.tasks:
            raise ValueError("Task ID does not exists.")
        
        task = self.__tasks[task_id]
        
        task.description = description
        
        self.repository.save_tasks(list(self.tasks.values()))
        
        return task
    
    def delete_task(self, task_id):
        if type(task_id) is not int:
            raise TypeError("Task ID must be an integer")
        
        if task_id not in self.tasks:
            raise ValueError("Task ID does not exists.")
        
        self.__tasks.pop(task_id)
        
        self.repository.save_tasks(list(self.tasks.values()))
    
    def change_task_status(self, task_id, status):
        if type(task_id) is not int:
            raise TypeError("Task ID must be an integer.")
        
        if task_id not in self.tasks:
            raise ValueError("Task ID does not exists.")
        
        task = self.__tasks[task_id]
        
        if status == "in_progress":
            task.mark_task_in_progress()
            
        elif status == "done":
            task.mark_task_done()
            
        else:
            raise KeyError("Task status must be either in progress or done")
        
        self.repository.save_tasks(list(self.tasks.values()))
        
    def list_all_tasks(self):
        return [
            task for task in self.tasks.values()
        ]
    
    def list_by_status(self, status):
        return [
            task for task in self.tasks.values()
            if task.status == status
        ]
        
    def list_all_not_done_tasks(self):
        return [
            task for task in self.tasks.values()
            if task.status != "done"
        ]
    
        