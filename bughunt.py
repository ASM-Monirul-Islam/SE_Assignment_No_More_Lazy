import pytest
from robbie_logic import TodoManager

@pytest.fixture
def tdm():
    return TodoManager()

def test_index_shift_bug(tdm):
    tdm.add_task('Task-1')
    tdm.add_task('Task-2')
    tdm.add_task('Task-3')
    tdm.add_task('Task-4')
    
    assert tdm.tasks[0]['name'] == 'Task-1'
    assert tdm.tasks[1]['name'] == 'Task-2'
    assert tdm.tasks[2]['name'] == 'Task-3'
    assert tdm.tasks[3]['name'] == 'Task-4'
    
    tdm.complete_task(0)
    tdm.complete_task(1)
    completed = tdm.get_tasks('completed')
    assert completed[0]['name'] == 'Task-1'
    assert completed[1]['name'] == 'Task-2'
    pending = tdm.get_tasks('pending')
    assert pending[0]['name'] == 'Task-3'
    assert pending[1]['name'] == 'Task-4'
    
    tdm.clear_completed()
    
    assert len(tdm.tasks) == 2
    
    # assert tdm.tasks[2]['name'] == 'Task-3'
    # assert tdm.tasks[3]['name'] == 'Task-4'
    
    assert tdm.tasks[0]['name'] == 'Task-3'
    assert tdm.tasks[1]['name'] == 'Task-4'