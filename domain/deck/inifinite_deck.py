from domain.cards.card_factory import CardFactory

class InfiniteDeck:
    def draw(self):
        return CardFactory.random_card()
