import json
from models import Task
class TaskRepository:
    def __init__(self, filepath):
        if not isinstance(filepath, str):
            raise TypeError("Invalid filepath.")
        
        self.__filepath = filepath
        
    @property
    def filepath(self):
        return self.__filepath
    
    # Load task data
    def load_all_tasks(self):
        "Load and reconstruct Task object."
        try:
            with open(self.filepath, "r", encoding="utf-8") as file:
                task_records = json.load(file)
                
                if not isinstance(task_records, list):
                    raise TypeError("Task records must be a list.")
                
                return [
                    Task.from_dict(task) for task in task_records
                ]
                
        except FileNotFoundError:
            return []
        
        except json.JSONDecodeError:
            print("Tasks data is corrupted.")
            return None
        
        except(ValueError, TypeError, KeyError) as error:
            print(f"Invalid Task records: {error}")
            return None
        
        except OSError as error:
            print(f"Unable to read file: {error}")
            return None
    
    def save_tasks(self, tasks):
        
        if tasks is None:
            raise ValueError("Cannot save after a failed load.")
        
        task_data = [
            task.to_dict() for task in tasks
        ]
        
        try:
            with open(self.filepath, "w", encoding="utf-8") as file:
                json.dump(task_data, file, indent=4)
            
            return True
        
        except OSError as error:
            print(f"Unable to save file: {error}")
            return False