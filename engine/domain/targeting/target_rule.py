from abc import ABC, abstractmethod
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from engine.domain.player.player import Player

class TargetRule(ABC):
    def __init__(self, min_targets: int = 1, max_targets: int = 1, allow_self: bool = False):
        self.min_targets = min_targets
        self.max_targets = max_targets
        self.allow_self = allow_self

    def validate(self, player: "Player", targets: List["Player"]) -> bool:
        """Valida se os targets escolhidos são válidos"""
        if not targets:
            return False
        if not self.allow_self and player in targets:
            return False
        if len(targets) < self.min_targets or len(targets) > self.max_targets:
            return False
        return True

    @abstractmethod
    def select(self, source: "Player", players: List["Player"]) -> List["Player"]:
        """Retorna uma lista de jogadores selecionados pelo TargetRule"""
        pass
