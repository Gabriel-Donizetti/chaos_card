from engine.domain.cards.card import Card
from engine.domain.effects.cancel import CancelEffect
from engine.domain.effects.bomb import BombEffect  # precisa existir
from engine.domain.costs.no_cost import NoCost
from engine.domain.targeting.strategies import SelfOnly


class DefuseCard(Card):
    def __init__(self):
        super().__init__(
            name="Defuse",
            cost=NoCost(),
            target_rule=SelfOnly()
        )

    def create_effects(self, player, targets):
        """
        Cria os efeitos da carta Defuse.
        Remove qualquer BombEffect ativo no alvo (normalmente o próprio jogador).
        """
        return [CancelEffect(targets[0], BombEffect)]
