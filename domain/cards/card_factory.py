import random

from domain.cards.card_registry import CardRegistry
from domain.cards.types.bomb import BombCard
from domain.cards.types.heal import HealCard
from domain.cards.types.poison import PoisonCard
from domain.cards.types.slipper_slap import SlipperSlapCard
from domain.cards.types.antidote import AntidoteCard

class CardFactory:
    """Gera cartas aleatórias usando o CardRegistry"""

    CARD_NAMES = ["Bomb", "Poison", "SlipperSlap", "Antidote", "Heal"]

    @staticmethod
    def _register_cards():
        CardRegistry.register("Bomb", BombCard)
        CardRegistry.register("Poison", PoisonCard)
        CardRegistry.register("SlipperSlap", SlipperSlapCard)
        CardRegistry.register("Antidote", AntidoteCard)
        CardRegistry.register("Heal", HealCard)

    @staticmethod
    def random_card(**kwargs):
        if not CardRegistry._registry:
            CardFactory._register_cards()

        card_name = random.choice(CardFactory.CARD_NAMES)
        return CardRegistry.create(card_name, **kwargs)

