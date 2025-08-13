from datetime import datetime

class Task:
    def __init__(self, id, description, priority='medium', due_date=None):
        self.id = id
        self.description = description
        self.priority = priority  # high, medium, low
        self.completed = False
        self.created_at = datetime.now().strftime('%Y-%m-%d %H:%M')
        self.due_date = due_date
        self.completed_at = None
    
    def toggle_completed(self):
        self.completed = not self.completed
        if self.completed:
            self.completed_at = datetime.now().strftime('%Y-%m-%d %H:%M')
        else:
            self.completed_at = None

class TodoList:
    def __init__(self, name):
        self.name = name
        self.tasks = []
        self.created_at = datetime.now().strftime('%Y-%m-%d %H:%M')
    
    def add_task(self, task):
        self.tasks.append(task)
    
    def remove_task(self, task_id):
        self.tasks = [task for task in self.tasks if task.id != task_id]
    
    def toggle_task(self, task_id):
        for task in self.tasks:
            if task.id == task_id:
                task.toggle_completed()
                break
    
    def get_completed_tasks(self):
        return [task for task in self.tasks if task.completed]
    
    def get_pending_tasks(self):
        return [task for task in self.tasks if not task.completed]
    
    def get_tasks_by_priority(self, priority):
        return [task for task in self.tasks if task.priority == priority]
