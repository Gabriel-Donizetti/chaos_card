class TurnManager:
    def __init__(self, players):
        self.players = players
        self.current_index = 0
        self.turn_number = 0

    def current_player(self):
        return self.players[self.current_index]

    def next(self):
        self.current_index = (self.current_index + 1) % len(self.players)
        self.turn_number += 1
