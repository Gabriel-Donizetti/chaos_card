from engine.domain.cards.card import Card
from engine.domain.effects.damage import DamageEffect
from engine.domain.costs.no_cost import NoCost
from engine.domain.targeting.strategies import SingleTarget

class SlipperSlapCard(Card):
    def __init__(self, damage=10):
        super().__init__(
            name="Slipper Slap",
            cost=NoCost(),
            target_rule=SingleTarget()
        )
        self.damage = damage

    def create_effects(self, player, targets):
        return [DamageEffect(targets[0], self.damage)]
