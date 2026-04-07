import pytest
from robbie_logic import TodoManager

@pytest.fixture
def tdm():
    return TodoManager()

def test_add_task(tdm):
    assert tdm.add_task(12345) == 'Success'
    assert tdm.add_task(None) == 'Error: Task name cannot be empty'