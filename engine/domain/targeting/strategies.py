from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from engine.domain.player.player import Player

from engine.domain.targeting.target_rule import TargetRule

class SingleTarget(TargetRule):
    def __init__(self, allow_self: bool = False):
        super().__init__(1, 1, allow_self)

    def select(self, source: "Player", players: List["Player"]) -> List["Player"]:
        options = [p for p in players if p != source or self.allow_self]

        if not options:
            return []

        while True:
            print("Choose a target:")
            for i, p in enumerate(options):
                print(f"{i}: {p.name} (life={p.life})")
            try:
                choice = int(input("Target index: "))
                if 0 <= choice < len(options):
                    return [options[choice]]
            except ValueError:
                pass
            print("Invalid choice, try again.")


class MultiTarget(TargetRule):
    def __init__(self, min_targets: int = 1, max_targets: int = None, allow_self: bool = False):
        if max_targets is None:
            max_targets = 99  # sem limite superior
        super().__init__(min_targets, max_targets, allow_self)

    def select(self, source: "Player", players: List["Player"]) -> List["Player"]:
        options = [p for p in players if p != source or self.allow_self]

        if not options:
            return []

        while True:
            print("Choose targets (comma-separated indices):")
            for i, p in enumerate(options):
                print(f"{i}: {p.name} (life={p.life})")
            indices = input("Targets: ")
            try:
                chosen = [options[int(i.strip())] for i in indices.split(",")]
                if self.min_targets <= len(chosen) <= self.max_targets:
                    return chosen
            except (ValueError, IndexError):
                pass
            print(f"Invalid number or index of targets. Please select between {self.min_targets} and {self.max_targets}.")


class SelfOnly(TargetRule):
    def __init__(self):
        super().__init__(1, 1, True)

    def select(self, source: "Player", players: List["Player"]) -> List["Player"]:
        return [source]


class OthersOnly(TargetRule):
    def __init__(self):
        super().__init__(1, 1, False)

    def select(self, source: "Player", players: List["Player"]) -> List["Player"]:
        options = [p for p in players if p != source]

        if not options:
            return []

        while True:
            print("Choose a target:")
            for i, p in enumerate(options):
                print(f"{i}: {p.name} (life={p.life})")
            try:
                choice = int(input("Target index: "))
                if 0 <= choice < len(options):
                    return [options[choice]]
            except ValueError:
                pass
            print("Invalid choice, try again.")
