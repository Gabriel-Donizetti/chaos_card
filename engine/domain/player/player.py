import uuid
from typing import List, Optional
from engine.domain.deck.hand import Hand
from engine.domain.effects.effect import Effect
from engine.application.actions.play_card import PlayCardAction
from engine.application.actions.pass_turn import PassTurnAction
from engine.infrastructure.logging import logger
from engine.domain.deck.deck import Deck

class Player:
    def __init__(self, name: str, life: int = 100, deck: Optional[Deck] = None):
        self.id = uuid.uuid4()
        self.name = name
        self.life = life
        self.deck = deck if deck else Deck([])
        self.hand = Hand()
        self.effects: List[Effect] = []

    def is_alive(self) -> bool:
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
        card = self.deck.draw()
        self.hand.add(card)
        logger.info(f"{self.name} draws a card: {card.name}")

    def take_action(self, card=None, targets: Optional[List["Player"]] = None):
        """
        Retorna uma ação pronta para execução.
        Se não passar carta ou targets válidos, retorna PassTurnAction.
        Se card.target_rule for SelfOnly, define automaticamente o próprio jogador como alvo.
        """
        if not card:
            return PassTurnAction(self)

        if getattr(card.target_rule, "__class__", None).__name__ == "SelfOnly":
            targets = [self]

        if not targets:
            return PassTurnAction(self)

        if card in self.hand.cards:
            self.hand.remove(card)
        return PlayCardAction(self, card, targets)

    def draw_starting_hand(self, n: int = 3):
        for _ in range(n):
            self.draw_card()
