from typing import List, Optional
import random
from engine.infrastructure.logging import logger
from engine.domain.cards.card_factory import CardFactory

class Deck:
    def __init__(self, initial_cards: Optional[List] = None):
        self.cards: List = initial_cards if initial_cards else []
        random.shuffle(self.cards)

    def draw(self):
        if self.cards:
            return self.cards.pop()
        card = CardFactory.random_card()
        logger.info(f"Deck vazio, gerando carta aleatória: {card.name}")
        return card

    def add(self, card):
        self.cards.append(card)

    def shuffle(self):
        random.shuffle(self.cards)
