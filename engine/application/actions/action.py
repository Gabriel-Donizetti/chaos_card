from abc import ABC, abstractmethod

class Action(ABC):
    def __init__(self, player):
        self.player = player

    @abstractmethod
    def execute(self):
        pass
