import pytest
from pydantic import ValidationError
from app.schemas import TaskCreate, TaskUpdate


def test_create_task_with_valid_title():
    task = TaskCreate(title="  Finish report  ")
    assert task.title == "Finish report"
    assert task.status == "todo"
    assert task.priority == "medium"


@pytest.mark.parametrize("title", ["", " ", "\t\n", "x" * 256])
def test_create_rejects_bad_title(title):
    with pytest.raises(ValidationError):
        TaskCreate(title=title)


def test_create_requires_title():
    with pytest.raises(ValidationError):
        TaskCreate()


def test_update_allows_partial_update():
    assert TaskUpdate(status="done").model_dump(exclude_unset=True) == {"status": "done"}


@pytest.mark.parametrize("title", ["", "   ", None, "x" * 256])
def test_update_rejects_bad_title(title):
    with pytest.raises(ValidationError):
        TaskUpdate(title=title)


def test_update_normalizes_title():
    assert TaskUpdate(title="  New title ").title == "New title"
