from typing import List, Optional, Dict
from src.task import Task, Priority, Status


class TaskManager:
    
    def __init__(self):
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1
    
    def add_task(
        self, 
        title: str, 
        priority: Priority = Priority.MEDIUM,
        description: Optional[str] = None
    ) -> Task:
        if not title or not title.strip():
            raise ValueError("El título no puede estar vacío")
        
        task = Task(
            id=self._next_id,
            title=title.strip(),
            priority=priority,
            description=description
        )
        
        self._tasks[task.id] = task
        self._next_id += 1
        
        return task
    
    def get_task(self, task_id: int) -> Optional[Task]:
        return self._tasks.get(task_id)
    
    def update_task(
        self,
        task_id: int,
        title: Optional[str] = None,
        priority: Optional[Priority] = None,
        status: Optional[Status] = None,
        description: Optional[str] = None
    ) -> Optional[Task]:
        task = self.get_task(task_id)
        
        if task is None:
            return None
        
        if title is not None:
            task.update_title(title)
        
        if priority is not None:
            task.update_priority(priority)
        
        if status is not None:
            task.update_status(status)
        
        if description is not None:
            task.description = description
        
        return task
    
    def delete_task(self, task_id: int) -> bool:
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False
    
    def get_all_tasks(self) -> List[Task]:
        return list(self._tasks.values())
    
    def get_by_status(self, status: Status) -> List[Task]:
        return [task for task in self._tasks.values() if task.status == status]
    
    def get_by_priority(self, priority: Priority) -> List[Task]:
        return [task for task in self._tasks.values() if task.priority == priority]
    
    def get_active_tasks(self) -> List[Task]:
        return [task for task in self._tasks.values() if task.is_active()]
    
    def get_completed_tasks(self) -> List[Task]:
        return [task for task in self._tasks.values() if task.is_completed()]
    
    def search_by_title(self, search_term: str) -> List[Task]:
        if not search_term:
            return []
        
        search_lower = search_term.lower()
        return [
            task for task in self._tasks.values() 
            if search_lower in task.title.lower()
        ]
    
    def count_tasks(self) -> int:
        return len(self._tasks)
    
    def count_by_status(self, status: Status) -> int:
        return len(self.get_by_status(status))
    
    def clear_all_tasks(self) -> None:
        self._tasks.clear()
        self._next_id = 1
    
    def get_tasks_sorted_by_priority(self, descending: bool = True) -> List[Task]:
        return sorted(
            self._tasks.values(),
            key=lambda task: task.priority.value,
            reverse=descending
        )
    
    def mark_as_completed(self, task_id: int) -> Optional[Task]:
        return self.update_task(task_id, status=Status.COMPLETED)
    
    def mark_as_in_progress(self, task_id: int) -> Optional[Task]:
        return self.update_task(task_id, status=Status.IN_PROGRESS)
