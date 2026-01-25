from typing import List
from engine.domain.deck.inifinite_deck import InfiniteDeck
from engine.domain.player.player import Player

class GameRoom:
    def __init__(self, players: List[Player], starting_hand: int = 3):
        if not (2 <= len(players) <= 10):
            raise ValueError("Game must have between 2 and 10 players")

        self.players = players
        self.starting_hand = starting_hand
        self._setup_players()

    def _setup_players(self):
        for player in self.players:
            player.deck = InfiniteDeck()
            player.draw_starting_hand(self.starting_hand)

    def alive_players(self) -> List[Player]:
        return [p for p in self.players if p.is_alive()]

    def remove_dead(self):
        self.players = self.alive_players()
