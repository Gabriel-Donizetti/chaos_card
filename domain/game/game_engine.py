import time
from infrastructure.logging import logger


class GameEngine:
    def __init__(self, game_room, turn_manager):
        self.game_room = game_room
        self.turn_manager = turn_manager
        self.running = False

    def start(self):
        logger.info("=== GAME STARTED ===")
        self.running = True

        while self.running:
            self.tick()

        logger.info("=== GAME FINISHED ===")

    def tick(self):
        self.game_room.remove_dead()

        if len(self.game_room.players) <= 1:
            self.end_game()
            return

        current_player = self.turn_manager.current_player()

        if not current_player.is_alive():
            logger.info(
                f"Skipping {current_player.name} (dead)"
            )
            self.turn_manager.next()
            return

        logger.info("-" * 40)
        logger.info(f"Turn {self.turn_manager.turn_number + 1}")
        logger.info(
            f"Current player: {current_player.name} "
            f"(life={current_player.life})"
        )

        current_player.on_turn_start()
        self.execute_turn(current_player)

        self.turn_manager.next()

    def execute_turn(self, player):
        logger.info(f"{player.name} draws a card")
        player.draw_card()

        action = player.take_action(self.game_room.players)

        if not action:
            logger.info(f"{player.name} skips the turn")
            return

        logger.info(
            f"{player.name} plays {action.card.name} "
            f"on {[t.name for t in action.targets]}"
        )

        action.execute()

    def end_game(self):
        self.running = False

        alive = [p for p in self.game_room.players if p.is_alive()]
        if alive:
            logger.info(f"🏆 Winner: {alive[0].name} (life={alive[0].life})")
        else:
            logger.info("No winners")
