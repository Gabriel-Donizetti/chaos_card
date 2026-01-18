import uuid
from typing import List

from domain.deck.hand import Hand
from domain.effects.effect import Effect

class Player:
    def __init__(self, name, life=100, deck=None):
        self.id = uuid.uuid4()
        self.name = name
        self.life = life
        self.deck = deck
        self.hand = Hand()
        self.effects: List[Effect] = []

    def is_alive(self):
        return self.life > 0

    def add_effect(self, effect: Effect):
        self.effects.append(effect)
        effect.on_apply()

    def remove_effect(self, effect: Effect):
        self.effects.remove(effect)
        effect.on_expire()

    def on_turn_start(self):
        for effect in self.effects[:]:
            effect.on_turn_start()
            effect.remaining_turns -= 1
            if effect.remaining_turns <= 0:
                self.remove_effect(effect)

    def draw_card(self):
        if not self.deck:
            return
        card = self.deck.draw()
        if card:
            self.hand.add(card)
            from infrastructure.logging import logger
            logger.info(f"{self.name} draws a card: {card.name}")

    def take_action(self, players):
        from application.actions.play_card import PlayCardAction

        if not self.hand.cards:
            print("No cards to play.")
            return None

        print(f"Your hand: {[card.name for card in self.hand.cards]}")
        choice = input("Choose card index to play (or 'pass'): ")

        if choice.lower() == "pass":
            return None

        try:
            card_index = int(choice)
            card = self.hand.cards[card_index]
        except (ValueError, IndexError):
            print("Invalid choice.")
            return None

        possible_targets = [p for p in players if p.is_alive() and p != self]
        targets = card.target_rule.select(source=self, players=possible_targets)

        if not targets:
            print("No valid targets for this card.")
            return None

        self.hand.remove(card)
        return PlayCardAction(self, card, targets)

    def draw_starting_hand(self, n=3):
        for _ in range(n):
            self.draw_card()