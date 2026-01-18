from domain.cards.card import Card
from domain.effects.heal import HealEffect
from domain.costs.no_cost import NoCost
from domain.targeting.strategies import SingleTarget

class HealCard(Card):
    def __init__(self, amount=2):
        super().__init__(
            name="Heal",
            cost=NoCost(),
            target_rule=SingleTarget)
        self.amount = amount

    def create_effects(self, player, targets):
        return [HealEffect(targets[0], self.amount)]
