from abc import ABC, abstractmethod

class Effect(ABC):
    def __init__(self, owner, remaining_turns: int):
        self.owner = owner
        self.remaining_turns = remaining_turns

    def can_be_removed(self) -> bool:
        return True

    def reduce_duration(self, turns: int):
        self.remaining_turns -= turns

    @abstractmethod
    def on_apply(self):
        pass

    @abstractmethod
    def on_turn_start(self):
        pass

    @abstractmethod
    def on_expire(self):
        pass
