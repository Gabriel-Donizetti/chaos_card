from engine.domain.cards.card_factory import CardFactory

class InfiniteDeck:
    """Deck infinito que gera cartas aleatórias usando a CardFactory"""

    def draw(self):
        return CardFactory.random_card()
