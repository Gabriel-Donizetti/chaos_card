import random
from engine.domain.cards.card_registry import CardRegistry
from engine.domain.cards.rarity import Rarity
from engine.domain.cards.types.bomb import BombCard
from engine.domain.cards.types.defuse import DefuseCard
from engine.domain.cards.types.heal import HealCard
from engine.domain.cards.types.poison import PoisonCard
from engine.domain.cards.types.slipper_slap import SlipperSlapCard
from engine.domain.cards.types.antidote import AntidoteCard

class CardFactory:
    """Gera cartas aleatórias usando CardRegistry com raridade"""

    CARD_POOL = [
        ("Bomb", Rarity.LEGENDARY),
        ("Poison", Rarity.RARE),
        ("SlipperSlap", Rarity.COMMON),
        ("Antidote", Rarity.RARE),
        ("Heal", Rarity.UNCOMMON),
        ("Defuse", Rarity.LEGENDARY)
    ]

    WEIGHTS = {
        Rarity.COMMON: 50,
        Rarity.UNCOMMON: 30,
        Rarity.RARE: 15,
        Rarity.LEGENDARY: 5
    }

    _registered = False

    @classmethod
    def _register_cards(cls):
        if cls._registered:
            return
        CardRegistry.register("Bomb", BombCard)
        CardRegistry.register("Poison", PoisonCard)
        CardRegistry.register("SlipperSlap", SlipperSlapCard)
        CardRegistry.register("Antidote", AntidoteCard)
        CardRegistry.register("Heal", HealCard)
        CardRegistry.register("Defuse", DefuseCard)
        cls._registered = True

    @classmethod
    def random_card(cls, **kwargs):
        cls._register_cards()

        names, weights = zip(*[(name, cls.WEIGHTS[rarity]) for name, rarity in cls.CARD_POOL])
        card_name = random.choices(names, weights=weights, k=1)[0]
        return CardRegistry.create(card_name, **kwargs)
