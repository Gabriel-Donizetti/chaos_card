from domain.cards.card import Card
from domain.effects.bomb import BombEffect
from domain.costs.no_cost import NoCost
from domain.targeting.strategies import SingleTarget


class BombCard(Card):
    def __init__(self, delay_turns=3):
        super().__init__(
            name="Bomb",
            cost=NoCost(),
            target_rule=SingleTarget()
        )
        self.delay_turns = delay_turns

    def create_effects(self, player, targets):
        return [BombEffect(targets[0], self.delay_turns)]

