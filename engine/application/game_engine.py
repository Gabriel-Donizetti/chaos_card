class GameEngine:
    def __init__(self, players):
        if len(players) < 2 or len(players) > 10:
            raise ValueError("Game requires 2 to 10 players")

        self.players = players
        self.current_player_index = 0
        self.turn_number = 0
        self.running = True

    def run(self):
        while self.running:
            self.turn_number += 1
            player = self._next_player()

            if not player:
                break

            self._start_turn(player)
            self._player_action(player)
            self._end_turn(player)

            self._check_game_over()

    def _next_player(self):
        alive_players = [p for p in self.players if p.is_alive()]
        if len(alive_players) <= 1:
            self.running = False
            return None

        while True:
            player = self.players[self.current_player_index]
            self.current_player_index = (
                self.current_player_index + 1
            ) % len(self.players)

            if player.is_alive():
                return player

    def _start_turn(self, player):
        for effect in list(player.effects):
            effect.on_turn_start()
            if effect.is_expired():
                player.effects.remove(effect)

    def _player_action(self, player):
        player.draw_card()

        action = player.choose_action(self.players)
        if action:
            action.execute()

    def _end_turn(self, player):
        for effect in list(player.effects):
            effect.on_turn_end()
            if effect.is_expired():
                player.effects.remove(effect)

    def _check_game_over(self):
        alive = [p for p in self.players if p.is_alive()]
        if len(alive) <= 1:
            self.running = False
