from abc import ABC, abstractmethod


class BasePlugin(ABC):

    def __init__(self, name: str, task_type: str):
        self.name = name
        self.task_type = task_type

    @abstractmethod
    def execute(self, request: str) -> dict:
        pass
