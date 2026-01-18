from typing import List
from domain.targeting.target_rule import TargetRule
from domain.player.player import Player

class SingleTarget(TargetRule):
    def __init__(self, allow_self: bool = False):
        super().__init__(1, 1, allow_self)

    def select(self, source: Player, players: List[Player]) -> List[Player]:
        options = [p for p in players if p != source or self.allow_self]
        print("Choose a target:")
        for i, p in enumerate(options):
            print(f"{i}: {p.name} (life={p.life})")

        choice = int(input("Target index: "))
        return [options[choice]]


class MultiTarget(TargetRule):
    def __init__(self, min_targets: int = 1, max_targets: int = None, allow_self: bool = False):
        if max_targets is None:
            max_targets = 99  # sem limite superior
        super().__init__(min_targets, max_targets, allow_self)

    def select(self, source: Player, players: List[Player]) -> List[Player]:
        options = [p for p in players if p != source or self.allow_self]
        print("Choose targets (comma-separated indices):")
        for i, p in enumerate(options):
            print(f"{i}: {p.name} (life={p.life})")

        indices = input("Targets: ")
        chosen = [options[int(i.strip())] for i in indices.split(",")]
        if len(chosen) < self.min_targets or len(chosen) > self.max_targets:
            print("Invalid number of targets, picking first available target")
            return [options[0]]
        return chosen


class SelfOnly(TargetRule):
    def __init__(self):
        super().__init__(1, 1, True)

    def select(self, source: Player, players: List[Player]) -> List[Player]:
        return [source]


class OthersOnly(TargetRule):
    def __init__(self):
        super().__init__(1, 1, False)

    def select(self, source: Player, players: List[Player]) -> List[Player]:
        options = [p for p in players if p != source]
        print("Choose a target:")
        for i, p in enumerate(options):
            print(f"{i}: {p.name} (life={p.life})")
        choice = int(input("Target index: "))
        return [options[choice]]
