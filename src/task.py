from enum import Enum
from dataclasses import dataclass
from typing import Optional
from datetime import datetime


class Priority(Enum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    URGENT = 4


class Status(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


@dataclass
class Task:
    id: int
    title: str
    priority: Priority = Priority.MEDIUM
    status: Status = Status.PENDING
    description: Optional[str] = None
    created_at: datetime = None
    updated_at: datetime = None
    
    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()
        if self.updated_at is None:
            self.updated_at = datetime.now()
        
        self._validate()
    
    def _validate(self):
        if not self.title or not self.title.strip():
            raise ValueError("El título no puede estar vacío")
        
        if self.id < 0:
            raise ValueError("El ID debe ser un número positivo")
        
        if not isinstance(self.priority, Priority):
            raise TypeError("Priority debe ser una instancia de Priority Enum")
        
        if not isinstance(self.status, Status):
            raise TypeError("Status debe ser una instancia de Status Enum")
    
    def update_status(self, new_status: Status) -> None:
        if not isinstance(new_status, Status):
            raise TypeError("new_status debe ser una instancia de Status Enum")
        
        self.status = new_status
        self.updated_at = datetime.now()
    
    def update_priority(self, new_priority: Priority) -> None:
        if not isinstance(new_priority, Priority):
            raise TypeError("new_priority debe ser una instancia de Priority Enum")
        
        self.priority = new_priority
        self.updated_at = datetime.now()
    
    def update_title(self, new_title: str) -> None:
        if not new_title or not new_title.strip():
            raise ValueError("El título no puede estar vacío")
        
        self.title = new_title.strip()
        self.updated_at = datetime.now()
    
    def is_completed(self) -> bool:
        return self.status == Status.COMPLETED
    
    def is_active(self) -> bool:
        return self.status in [Status.PENDING, Status.IN_PROGRESS]
    
    def to_dict(self) -> dict:
        return {
            'id': self.id,
            'title': self.title,
            'priority': self.priority.name,
            'status': self.status.value,
            'description': self.description,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    def __str__(self) -> str:
        return f"Task(id={self.id}, title='{self.title}', priority={self.priority.name}, status={self.status.value})"
    
    def __repr__(self) -> str:
        return self.__str__()
