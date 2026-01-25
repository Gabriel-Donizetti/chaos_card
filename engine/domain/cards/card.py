from abc import ABC, abstractmethod
from typing import List

class Card(ABC):
    def __init__(self, name, cost, target_rule):
        self.name = name
        self.cost = cost
        self.target_rule = target_rule

    def can_play(self, player, targets) -> bool:
        return (
            self.cost.can_pay(player)
            and self.target_rule.validate(player, targets)
        )

    def play(self, player, targets):
        self.cost.pay(player)
        effects = self.create_effects(player, targets)
        for effect in effects:
            effect.owner.add_effect(effect)
        return effects

    @abstractmethod
    def create_effects(self, player, targets) -> List["Effect"]:
        pass
