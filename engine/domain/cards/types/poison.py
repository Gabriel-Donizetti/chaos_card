from engine.domain.cards.card import Card
from engine.domain.effects.poison import PoisonEffect
from engine.domain.costs.life_cost import LifeCost
from engine.domain.targeting.strategies import SingleTarget

class PoisonCard(Card):
    def __init__(self, turns=5, damage=5):
        super().__init__(
            name="Poison",
            cost=LifeCost(5),
            target_rule=SingleTarget()
        )
        self.turns = turns
        self.damage = damage

    def create_effects(self, player, targets):
        return [PoisonEffect(targets[0], self.turns, self.damage)]
