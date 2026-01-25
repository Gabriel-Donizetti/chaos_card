class Hand:
    def __init__(self):
        self.cards = []

    def add(self, card):
        self.cards.append(card)

    def pop(self):
        return self.cards.pop(0) if self.cards else None

    def is_empty(self):
        return len(self.cards) == 0

    def remove(self, card):
        self.cards.remove(card)