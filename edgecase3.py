import pytest
from robbie_logic import TodoManager

@pytest.fixture
def tdm():
    return TodoManager()

def test_get_tasks(tdm):
    tdm.add_task('Assignment')
    tdm.add_task('Forum')
    task = tdm.get_tasks('eating_cake')
    assert len(task) == 2
    assert task[0]['name'] == 'Assignment'
    assert task[1]['name'] == 'Forum'