from domain.cards.card import Card
from domain.effects.poison import PoisonEffect
from domain.costs.life_cost import LifeCost
from domain.targeting.strategies import SingleTarget

class PoisonCard(Card):
    def __init__(self, turns=5, damage=2):
        super().__init__(
            name="Poison",
            cost=LifeCost(1),
            target_rule=SingleTarget()
        )
        self.turns = turns
        self.damage = damage

    def create_effects(self, player, targets):
        return [PoisonEffect(targets[0], self.turns, self.damage)]
