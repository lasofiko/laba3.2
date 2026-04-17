from typing import Iterable, Iterator, Callable, Optional
from src.models.task import Task

class TaskQueue(Iterable[Task]):

    def __init__(self, tasks: Optional[Iterable[Task]] = None):
        self._tasks = list(tasks) if tasks else []

    def add(self, task: Task) -> None:
        self._tasks.append(task)

    def extend(self, tasks: Iterable[Task]) -> None:
        self._tasks.extend(tasks)

    def __iter__(self) -> Iterator[Task]:
        for task in self._tasks:
            yield task

    def __len__(self) -> int:
        return len(self._tasks)

    def __repr__(self) -> str:
        return f"TaskQueue(size={len(self)})"

    def filter_by_status(self, status: str) -> Iterator[Task]:
        return (task for task in self if task.status == status)

    def filter_by_priority(self, mini: int) -> Iterator[Task]:
        return (
            task for task in self
            if task.priority_level >= mini
        )

    def filter(self, predicate: Callable[[Task], bool]) -> Iterator[Task]:
        for task in self:
            if predicate(task):
                yield task

    def active(self) -> Iterator[Task]:
        return (task for task in self if task.is_active)

    def completed(self) -> Iterator[Task]:
        return (task for task in self if task.is_completed)

    def map(self, func: Callable[[Task], object]) -> Iterator:
        for task in self:
            yield func(task)

    def process(self, func: Callable[[Task], None]) -> None:
        for task in self:
            func(task)