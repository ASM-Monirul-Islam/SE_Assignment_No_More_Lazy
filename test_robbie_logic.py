import pytest
from robbie_logic import TodoManager

@pytest.fixture
def tdm():
    return TodoManager()

# Testing add_task()

# 1. Adding a valid task
def test_add_normal_task(tdm):
    assert tdm.add_task('Assignment') == 'Success'
    assert len(tdm.tasks) == 1
    assert tdm.tasks[0]['name'] == 'Assignment'
    assert tdm.tasks[0]['completed'] == False

# 2. Adding integer as task
def test_add_non_string_task(tdm):
    assert tdm.add_task(123) == 'Success'
    assert len(tdm.tasks) == 1
    assert tdm.tasks[0]['name'] == 123
    assert tdm.tasks[0]['completed'] == False

# 3. Adding an empty task
def test_add_empty_task(tdm):
    assert tdm.add_task('') == 'Error: Task name cannot be empty'
    assert len(tdm.tasks) == 0

# 4. Adding None as task
def test_add_none_task(tdm):
    assert tdm.add_task(None) == 'Error: Task name cannot be empty'
    assert len(tdm.tasks) == 0
    
# Testing complete_task()

# 5. Completing a valid task
def test_completing_valid_task(tdm):
    tdm.add_task('Assignmenet')
    assert tdm.tasks[0]['completed'] is False
    assert tdm.complete_task(0) == True
    assert tdm.tasks[0]['completed'] is True
    
# 6. Completing an invalid task
def test_completing_invalid_task(tdm):
    tdm.add_task('Assignment')
    assert tdm.complete_task(-1) == False
    
# Testing get_tasks()

# 7. Get all tasks
def test_get_all_tasks(tdm):
    tdm.add_task('Assignment')
    tdm.add_task('Lab Report')
    task = tdm.get_tasks()
    assert len(task) == 2
    
# 8. Get the completed tasks
def test_get_completed_tasks(tdm):
    tdm.add_task('Assignment')
    tdm.add_task('Lab Report')
    tdm.add_task('Forum')
    tdm.complete_task(0)
    completed = tdm.get_tasks('completed')
    assert len(completed) == 1
    assert tdm.tasks[0]['completed'] is True
    
# 9. Get the pending tasks
def test_get_pending_tasks(tdm):
    tdm.add_task('Assignment')
    tdm.add_task('Lab Report')
    tdm.add_task('Forum')
    tdm.complete_task(0)
    pending = tdm.get_tasks('pending')
    assert len(pending) == 2
    assert tdm.tasks[0]['completed'] is True
    assert tdm.tasks[1]['completed'] is False
    assert tdm.tasks[2]['completed'] is False

# 10. Invalid filter type
def test_invalid_filter_type(tdm):
    tdm.add_task('Assignment')
    task = tdm.get_tasks('invalid_type')
    assert len(task) == 1
    assert task[0]['name'] == 'Assignment'

# Testing clear_completed()

# 11. Clearing completed tasks and getting the number of removed tasks
def test_clear_completed_tasks(tdm):
    tdm.add_task('Assignment')
    tdm.add_task('Lab Report')
    tdm.add_task('Forum')
    tdm.complete_task(0)
    assert tdm.clear_completed() == 1

# 12. Clearning completed tasks and getting the number of remaining tasks
def test_get_remaining_tasks(tdm):
    tdm.add_task('Assignment')
    tdm.add_task('Lab Report')
    tdm.add_task('Forum')
    tdm.complete_task(0)
    tdm.complete_task(1)
    tdm.clear_completed()
    remaining_tasks = len(tdm.tasks)
    assert remaining_tasks == 1