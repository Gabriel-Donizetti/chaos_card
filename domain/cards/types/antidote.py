from domain.cards.card import Card
from domain.effects.cancel import CancelEffect
from domain.effects.poison import PoisonEffect
from domain.costs.no_cost import NoCost
from domain.targeting.strategies import SingleTarget

class AntidoteCard(Card):
    def __init__(self):
        super().__init__(
            name="Antidote",
            cost=NoCost(),
            target_rule=SingleTarget()
        )

    def create_effects(self, player, targets):
        return [CancelEffect(targets[0], PoisonEffect)]
