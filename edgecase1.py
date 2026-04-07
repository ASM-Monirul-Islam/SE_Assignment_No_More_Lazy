import pytest
from robbie_logic import TodoManager

@pytest.fixture
def tdm():
    return TodoManager()

def test_complete_task(tdm):
    tdm.add_task('Assignment')
    assert tdm.complete_task(-1) == False
    assert tdm.complete_task(99) == False