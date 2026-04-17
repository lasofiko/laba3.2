import pytest
from src.models.task import Task
from src.models.task_queue import TaskQueue


def create_tasks():
    return [
        Task(1, "A", "low"),
        Task(2, "B", "high"),
        Task(3, "C", "critical"),
    ]

def test_iteration():
    queue = TaskQueue(create_tasks())
    ids = [t.id for t in queue]
    assert ids == ["1", "2", "3"]

def test_repeatable_iteration():
    queue = TaskQueue(create_tasks())
    first = list(queue)
    second = list(queue)
    assert first == second

def test_filter():
    queue = TaskQueue(create_tasks())
    high = list(queue.filter_by_priority(3))
    assert len(high) == 2

def test_filter_status():
    queue = TaskQueue(create_tasks())
    queue._tasks[0].complete()
    completed = list(queue.completed())
    assert len(completed) == 1

def test_map():
    queue = TaskQueue(create_tasks())
    descriptions = list(queue.map(lambda t: t.description))
    assert descriptions == ["A", "B", "C"]

def test_len():
    queue = TaskQueue(create_tasks())
    assert len(queue) == 3

def test_add():
    queue = TaskQueue()
    task = Task(10, "X")
    queue.add(task)

    assert len(queue) == 1
    assert list(queue)[0] == task

def test_active_tasks():
    queue = TaskQueue(create_tasks())
    queue._tasks[0].complete()
    active = list(queue.active())
    assert len(active) == 2

def test_process():
    queue = TaskQueue(create_tasks())
    collected = []
    def collect(task):
        collected.append(task.id)
    queue.process(collect)
    assert collected == ["1", "2", "3"]