from engine.domain.cards.card import Card
from engine.domain.effects.heal import HealEffect
from engine.domain.costs.no_cost import NoCost
from engine.domain.targeting.strategies import SelfOnly


class HealCard(Card):
    def __init__(self, amount=5):
        super().__init__(
            name="Heal",
            cost=NoCost(),
            target_rule=SelfOnly())
        self.amount = amount

    def create_effects(self, player, targets):
        return [HealEffect(targets[0], self.amount)]
