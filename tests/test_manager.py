import pytest
from src.task_manager import TaskManager
from src.task import Task, Priority, Status


class TestTaskManagerCreation:
    
    def test_create_task_manager(self):
        manager = TaskManager()
        
        assert manager is not None
        assert manager.count_tasks() == 0
    
    def test_initial_next_id_is_one(self):
        manager = TaskManager()
        
        task = manager.add_task("First Task")
        
        assert task.id == 1


class TestTaskManagerAddTask:
    
    def test_add_task_with_title_only(self):
        manager = TaskManager()
        
        task = manager.add_task("New Task")
        
        assert task.id == 1
        assert task.title == "New Task"
        assert task.priority == Priority.MEDIUM
        assert task.status == Status.PENDING
        assert manager.count_tasks() == 1
    
    def test_add_task_with_priority(self):
        manager = TaskManager()
        
        task = manager.add_task("Urgent Task", priority=Priority.URGENT)
        
        assert task.priority == Priority.URGENT
    
    def test_add_task_with_description(self):
        manager = TaskManager()
        
        task = manager.add_task("Task", description="Task details")
        
        assert task.description == "Task details"
    
    def test_add_multiple_tasks_increments_id(self):
        manager = TaskManager()
        
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")
        task3 = manager.add_task("Task 3")
        
        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3
        assert manager.count_tasks() == 3
    
    def test_add_task_with_empty_title_raises_error(self):
        manager = TaskManager()
        
        with pytest.raises(ValueError, match="El título no puede estar vacío"):
            manager.add_task("")
    
    def test_add_task_strips_whitespace(self):
        manager = TaskManager()
        
        task = manager.add_task("  Task with spaces  ")
        
        assert task.title == "Task with spaces"


class TestTaskManagerGetTask:
    
    def test_get_existing_task(self):
        manager = TaskManager()
        task = manager.add_task("Test Task")
        
        retrieved = manager.get_task(task.id)
        
        assert retrieved is not None
        assert retrieved.id == task.id
        assert retrieved.title == task.title
    
    def test_get_non_existing_task_returns_none(self):
        manager = TaskManager()
        
        result = manager.get_task(999)
        
        assert result is None
    
    def test_get_all_tasks_empty(self):
        manager = TaskManager()
        
        tasks = manager.get_all_tasks()
        
        assert tasks == []
    
    def test_get_all_tasks_with_multiple(self):
        manager = TaskManager()
        manager.add_task("Task 1")
        manager.add_task("Task 2")
        manager.add_task("Task 3")
        
        tasks = manager.get_all_tasks()
        
        assert len(tasks) == 3


class TestTaskManagerUpdateTask:
    
    def test_update_task_title(self):
        manager = TaskManager()
        task = manager.add_task("Old Title")
        
        updated = manager.update_task(task.id, title="New Title")
        
        assert updated is not None
        assert updated.title == "New Title"
    
    def test_update_task_priority(self):
        manager = TaskManager()
        task = manager.add_task("Task")
        
        updated = manager.update_task(task.id, priority=Priority.HIGH)
        
        assert updated.priority == Priority.HIGH
    
    def test_update_task_status(self):
        manager = TaskManager()
        task = manager.add_task("Task")
        
        updated = manager.update_task(task.id, status=Status.COMPLETED)
        
        assert updated.status == Status.COMPLETED
    
    def test_update_task_description(self):
        manager = TaskManager()
        task = manager.add_task("Task")
        
        updated = manager.update_task(task.id, description="New description")
        
        assert updated.description == "New description"
    
    def test_update_multiple_fields(self):
        manager = TaskManager()
        task = manager.add_task("Task")
        
        updated = manager.update_task(
            task.id,
            title="Updated",
            priority=Priority.URGENT,
            status=Status.IN_PROGRESS
        )
        
        assert updated.title == "Updated"
        assert updated.priority == Priority.URGENT
        assert updated.status == Status.IN_PROGRESS
    
    def test_update_non_existing_task_returns_none(self):
        manager = TaskManager()
        
        result = manager.update_task(999, title="New Title")
        
        assert result is None


class TestTaskManagerDeleteTask:
    
    def test_delete_existing_task(self):
        manager = TaskManager()
        task = manager.add_task("Task to delete")
        
        result = manager.delete_task(task.id)
        
        assert result is True
        assert manager.count_tasks() == 0
        assert manager.get_task(task.id) is None
    
    def test_delete_non_existing_task(self):
        manager = TaskManager()
        
        result = manager.delete_task(999)
        
        assert result is False
    
    def test_delete_task_from_multiple(self):
        manager = TaskManager()
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")
        task3 = manager.add_task("Task 3")
        
        manager.delete_task(task2.id)
        
        assert manager.count_tasks() == 2
        assert manager.get_task(task1.id) is not None
        assert manager.get_task(task2.id) is None
        assert manager.get_task(task3.id) is not None


class TestTaskManagerFilterByStatus:
    
    def test_get_by_status_pending(self):
        manager = TaskManager()
        manager.add_task("Task 1")
        manager.add_task("Task 2")
        task3 = manager.add_task("Task 3")
        manager.update_task(task3.id, status=Status.COMPLETED)
        
        pending_tasks = manager.get_by_status(Status.PENDING)
        
        assert len(pending_tasks) == 2
    
    def test_get_by_status_completed(self):
        manager = TaskManager()
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")
        manager.update_task(task1.id, status=Status.COMPLETED)
        manager.update_task(task2.id, status=Status.COMPLETED)
        
        completed_tasks = manager.get_by_status(Status.COMPLETED)
        
        assert len(completed_tasks) == 2
    
    def test_get_by_status_empty_result(self):
        manager = TaskManager()
        manager.add_task("Task 1")
        
        cancelled_tasks = manager.get_by_status(Status.CANCELLED)
        
        assert len(cancelled_tasks) == 0


class TestTaskManagerFilterByPriority:
    
    def test_get_by_priority_high(self):
        manager = TaskManager()
        manager.add_task("Task 1", priority=Priority.HIGH)
        manager.add_task("Task 2", priority=Priority.LOW)
        manager.add_task("Task 3", priority=Priority.HIGH)
        
        high_priority_tasks = manager.get_by_priority(Priority.HIGH)
        
        assert len(high_priority_tasks) == 2
    
    def test_get_by_priority_urgent(self):
        manager = TaskManager()
        manager.add_task("Task 1", priority=Priority.URGENT)
        manager.add_task("Task 2")
        
        urgent_tasks = manager.get_by_priority(Priority.URGENT)
        
        assert len(urgent_tasks) == 1
        assert urgent_tasks[0].priority == Priority.URGENT


class TestTaskManagerActiveAndCompleted:
    
    def test_get_active_tasks(self):
        manager = TaskManager()
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")
        task3 = manager.add_task("Task 3")
        manager.update_task(task2.id, status=Status.IN_PROGRESS)
        manager.update_task(task3.id, status=Status.COMPLETED)
        
        active_tasks = manager.get_active_tasks()
        
        assert len(active_tasks) == 2
    
    def test_get_completed_tasks(self):
        manager = TaskManager()
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")
        manager.update_task(task1.id, status=Status.COMPLETED)
        
        completed_tasks = manager.get_completed_tasks()
        
        assert len(completed_tasks) == 1
        assert completed_tasks[0].id == task1.id


class TestTaskManagerSearch:
    
    def test_search_by_title_exact_match(self):
        manager = TaskManager()
        manager.add_task("Buy groceries")
        manager.add_task("Clean house")
        
        results = manager.search_by_title("Buy groceries")
        
        assert len(results) == 1
        assert results[0].title == "Buy groceries"
    
    def test_search_by_title_partial_match(self):
        manager = TaskManager()
        manager.add_task("Buy groceries")
        manager.add_task("Buy books")
        manager.add_task("Clean house")
        
        results = manager.search_by_title("Buy")
        
        assert len(results) == 2
    
    def test_search_by_title_case_insensitive(self):
        manager = TaskManager()
        manager.add_task("Buy Groceries")
        
        results = manager.search_by_title("buy groceries")
        
        assert len(results) == 1
    
    def test_search_by_title_empty_term(self):
        manager = TaskManager()
        manager.add_task("Task")
        
        results = manager.search_by_title("")
        
        assert len(results) == 0
    
    def test_search_by_title_no_results(self):
        manager = TaskManager()
        manager.add_task("Task 1")
        
        results = manager.search_by_title("NonExistent")
        
        assert len(results) == 0


class TestTaskManagerCounting:
    
    def test_count_tasks_empty(self):
        manager = TaskManager()
        
        assert manager.count_tasks() == 0
    
    def test_count_tasks_multiple(self):
        manager = TaskManager()
        manager.add_task("Task 1")
        manager.add_task("Task 2")
        manager.add_task("Task 3")
        
        assert manager.count_tasks() == 3
    
    def test_count_by_status(self):
        manager = TaskManager()
        task1 = manager.add_task("Task 1")
        manager.add_task("Task 2")
        manager.add_task("Task 3")
        manager.update_task(task1.id, status=Status.COMPLETED)
        
        pending_count = manager.count_by_status(Status.PENDING)
        completed_count = manager.count_by_status(Status.COMPLETED)
        
        assert pending_count == 2
        assert completed_count == 1


class TestTaskManagerSorting:
    
    def test_sort_by_priority_descending(self):
        manager = TaskManager()
        manager.add_task("Task 1", priority=Priority.LOW)
        manager.add_task("Task 2", priority=Priority.URGENT)
        manager.add_task("Task 3", priority=Priority.MEDIUM)
        
        sorted_tasks = manager.get_tasks_sorted_by_priority(descending=True)
        
        assert sorted_tasks[0].priority == Priority.URGENT
        assert sorted_tasks[1].priority == Priority.MEDIUM
        assert sorted_tasks[2].priority == Priority.LOW
    
    def test_sort_by_priority_ascending(self):
        manager = TaskManager()
        manager.add_task("Task 1", priority=Priority.HIGH)
        manager.add_task("Task 2", priority=Priority.LOW)
        
        sorted_tasks = manager.get_tasks_sorted_by_priority(descending=False)
        
        assert sorted_tasks[0].priority == Priority.LOW
        assert sorted_tasks[1].priority == Priority.HIGH


class TestTaskManagerQuickActions:
    
    def test_mark_as_completed(self):
        manager = TaskManager()
        task = manager.add_task("Task")
        
        result = manager.mark_as_completed(task.id)
        
        assert result is not None
        assert result.status == Status.COMPLETED
    
    def test_mark_as_in_progress(self):
        manager = TaskManager()
        task = manager.add_task("Task")
        
        result = manager.mark_as_in_progress(task.id)
        
        assert result is not None
        assert result.status == Status.IN_PROGRESS
    
    def test_clear_all_tasks(self):
        manager = TaskManager()
        manager.add_task("Task 1")
        manager.add_task("Task 2")
        
        manager.clear_all_tasks()
        
        assert manager.count_tasks() == 0
    
    def test_clear_all_resets_next_id(self):
        manager = TaskManager()
        manager.add_task("Task 1")
        manager.add_task("Task 2")
        manager.clear_all_tasks()
        
        new_task = manager.add_task("New Task")
        
        assert new_task.id == 1


class TestTaskManagerIntegration:
    
    def test_complete_workflow(self):
        manager = TaskManager()
        
        task1 = manager.add_task("Task 1", priority=Priority.HIGH)
        task2 = manager.add_task("Task 2", priority=Priority.LOW)
        task3 = manager.add_task("Task 3", priority=Priority.MEDIUM)
        
        manager.update_task(task1.id, status=Status.IN_PROGRESS)
        manager.mark_as_completed(task2.id)
        
        assert manager.count_tasks() == 3
        assert manager.count_by_status(Status.IN_PROGRESS) == 1
        assert manager.count_by_status(Status.COMPLETED) == 1
        assert manager.count_by_status(Status.PENDING) == 1
        
        active = manager.get_active_tasks()
        assert len(active) == 2
        
        completed = manager.get_completed_tasks()
        assert len(completed) == 1