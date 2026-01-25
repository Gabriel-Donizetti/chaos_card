from engine.domain.cards.card import Card
from engine.domain.effects.cancel import CancelEffect
from engine.domain.effects.poison import PoisonEffect
from engine.domain.costs.no_cost import NoCost
from engine.domain.targeting.strategies import SelfOnly


class AntidoteCard(Card):
    def __init__(self):
        super().__init__(
            name="Antidote",
            cost=NoCost(),
            target_rule=SelfOnly()
        )

    def create_effects(self, player, targets):
        return [CancelEffect(targets[0], PoisonEffect)]
