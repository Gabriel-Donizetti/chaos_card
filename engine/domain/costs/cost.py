from abc import ABC, abstractmethod

class Cost(ABC):
    @abstractmethod
    def can_pay(self, player) -> bool:
        pass

    @abstractmethod
    def pay(self, player):
        pass
