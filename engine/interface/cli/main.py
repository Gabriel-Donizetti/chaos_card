from engine.application.controller.game_controller import GameController
from engine.domain.player.player import Player
from engine.domain.game.game_room import GameRoom
from engine.domain.game.turn_manager import TurnManager

# Cria jogadores
players = [
    Player("Alice"),
    Player("Bob"),
    Player("Charlie"),
]

# Cria a sala de jogo, distribuindo 3 cartas iniciais para cada jogador
game_room = GameRoom(players, starting_hand=3)

# Cria o gerenciador de turnos
turn_manager = TurnManager(game_room.players)

# Cria o controller, responsável por executar os turnos e aplicar ações
controller = GameController(
    game_room=game_room,
    turn_manager=turn_manager,
    turn_delay=1.0  # segundos entre turnos para ver no log
)

# Inicia o jogo
controller.start_game()

# Mostra vencedor
winner = controller.get_winner()
if winner:
    print(f"\nWinner: {winner.name}")
else:
    print("\nNo winner")
