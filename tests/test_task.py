import pytest
from datetime import datetime
from src.task import Task, Priority, Status


class TestTaskCreation:
    
    def test_create_task_with_minimum_params(self):
        task = Task(id=1, title="Test Task")
        
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.priority == Priority.MEDIUM
        assert task.status == Status.PENDING
        assert task.description is None
        assert isinstance(task.created_at, datetime)
        assert isinstance(task.updated_at, datetime)
    
    def test_create_task_with_all_params(self):
        created = datetime.now()
        
        task = Task(
            id=1,
            title="Complete Task",
            priority=Priority.HIGH,
            status=Status.IN_PROGRESS,
            description="Task description",
            created_at=created
        )
        
        assert task.id == 1
        assert task.title == "Complete Task"
        assert task.priority == Priority.HIGH
        assert task.status == Status.IN_PROGRESS
        assert task.description == "Task description"
        assert task.created_at == created
    
    def test_create_task_with_empty_title_raises_error(self):
        with pytest.raises(ValueError, match="El título no puede estar vacío"):
            Task(id=1, title="")
    
    def test_create_task_with_whitespace_title_raises_error(self):
        with pytest.raises(ValueError, match="El título no puede estar vacío"):
            Task(id=1, title="   ")
    
    def test_create_task_with_negative_id_raises_error(self):
        with pytest.raises(ValueError, match="El ID debe ser un número positivo"):
            Task(id=-1, title="Test")
    
    def test_create_task_with_invalid_priority_raises_error(self):
        with pytest.raises(TypeError, match="Priority debe ser una instancia de Priority Enum"):
            Task(id=1, title="Test", priority="HIGH")
    
    def test_create_task_with_invalid_status_raises_error(self):
        with pytest.raises(TypeError, match="Status debe ser una instancia de Status Enum"):
            Task(id=1, title="Test", status="completed")


class TestTaskUpdate:
    
    def test_update_status(self):
        task = Task(id=1, title="Test")
        old_updated = task.updated_at
        
        task.update_status(Status.COMPLETED)
        
        assert task.status == Status.COMPLETED
        assert task.updated_at > old_updated
    
    def test_update_status_with_invalid_type_raises_error(self):
        task = Task(id=1, title="Test")
        
        with pytest.raises(TypeError, match="new_status debe ser una instancia de Status Enum"):
            task.update_status("completed")
    
    def test_update_priority(self):
        task = Task(id=1, title="Test")
        old_updated = task.updated_at
        
        task.update_priority(Priority.URGENT)
        
        assert task.priority == Priority.URGENT
        assert task.updated_at > old_updated
    
    def test_update_priority_with_invalid_type_raises_error(self):
        task = Task(id=1, title="Test")
        
        with pytest.raises(TypeError, match="new_priority debe ser una instancia de Priority Enum"):
            task.update_priority("URGENT")
    
    def test_update_title(self):
        task = Task(id=1, title="Old Title")
        old_updated = task.updated_at
        
        task.update_title("New Title")
        
        assert task.title == "New Title"
        assert task.updated_at > old_updated
    
    def test_update_title_strips_whitespace(self):
        task = Task(id=1, title="Test")
        
        task.update_title("  New Title  ")
        
        assert task.title == "New Title"
    
    def test_update_title_with_empty_raises_error(self):
        task = Task(id=1, title="Test")
        
        with pytest.raises(ValueError, match="El título no puede estar vacío"):
            task.update_title("")


class TestTaskQueries:
    
    def test_is_completed_returns_true_for_completed_task(self):
        task = Task(id=1, title="Test", status=Status.COMPLETED)
        
        assert task.is_completed() is True
    
    def test_is_completed_returns_false_for_pending_task(self):
        task = Task(id=1, title="Test", status=Status.PENDING)
        
        assert task.is_completed() is False
    
    def test_is_active_returns_true_for_pending(self):
        task = Task(id=1, title="Test", status=Status.PENDING)
        
        assert task.is_active() is True
    
    def test_is_active_returns_true_for_in_progress(self):
        task = Task(id=1, title="Test", status=Status.IN_PROGRESS)
        
        assert task.is_active() is True
    
    def test_is_active_returns_false_for_completed(self):
        task = Task(id=1, title="Test", status=Status.COMPLETED)
        
        assert task.is_active() is False
    
    def test_is_active_returns_false_for_cancelled(self):
        task = Task(id=1, title="Test", status=Status.CANCELLED)
        
        assert task.is_active() is False


class TestTaskSerialization:
    
    def test_to_dict_returns_correct_structure(self):
        task = Task(
            id=1,
            title="Test Task",
            priority=Priority.HIGH,
            description="Test description"
        )
        
        result = task.to_dict()
        
        assert result['id'] == 1
        assert result['title'] == "Test Task"
        assert result['priority'] == "HIGH"
        assert result['status'] == "pending"
        assert result['description'] == "Test description"
        assert 'created_at' in result
        assert 'updated_at' in result
    
    def test_str_representation(self):
        task = Task(id=1, title="Test", priority=Priority.LOW)
        
        result = str(task)
        
        assert "Task(id=1" in result
        assert "title='Test'" in result
        assert "priority=LOW" in result
        assert "status=pending" in result
    
    def test_repr_representation(self):
        task = Task(id=1, title="Test")
        
        result = repr(task)
        
        assert "Task(id=1" in result
        assert "title='Test'" in result


class TestPriorityEnum:
    
    def test_priority_values(self):
        assert Priority.LOW.value == 1
        assert Priority.MEDIUM.value == 2
        assert Priority.HIGH.value == 3
        assert Priority.URGENT.value == 4
    
    def test_priority_comparison(self):
        assert Priority.URGENT.value > Priority.HIGH.value
        assert Priority.HIGH.value > Priority.MEDIUM.value
        assert Priority.MEDIUM.value > Priority.LOW.value


class TestStatusEnum:
    
    def test_status_values(self):
        assert Status.PENDING.value == "pending"
        assert Status.IN_PROGRESS.value == "in_progress"
        assert Status.COMPLETED.value == "completed"
        assert Status.CANCELLED.value == "cancelled"
