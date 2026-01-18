from domain.game.game_engine import GameEngine
from domain.game.turn_manager import TurnManager
from domain.game.game_room import GameRoom
from domain.player.player import Player
from infrastructure.logging import logger

players = [
    Player("Alice"),
    Player("Bob"),
    Player("Charlie"),
]

game_room = GameRoom(players, starting_hand=3)

turn_manager = TurnManager(game_room.players)

engine = GameEngine(
    game_room=game_room,
    turn_manager=turn_manager
)


engine.start()

alive = [p for p in game_room.players if p.is_alive()]
if alive:
    logger.info(f"Winner: {alive[0].name}")
else:
    logger.info("No winner, everyone died")
