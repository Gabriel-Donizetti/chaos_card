import time
from typing import List
from engine.infrastructure.logging import logger
from engine.application.actions.play_card import PlayCardAction
from engine.application.actions.pass_turn import PassTurnAction
from engine.domain.player.player import Player
from engine.domain.game.game_room import GameRoom
from engine.domain.game.turn_manager import TurnManager


class GameController:
    """Controla o fluxo do jogo: turnos, ações, efeitos e fim de jogo."""

    def __init__(self, game_room: GameRoom, turn_manager: TurnManager, turn_delay: float = 2.0):
        self.game_room = game_room
        self.turn_manager = turn_manager
        self.turn_delay = turn_delay
        self.running = False

    def start_game(self):
        """Loop principal do jogo"""
        self.running = True
        logger.info("=== GAME STARTED ===")
        while self.running:
            self.tick()

    def tick(self):
        """Executa um turno"""
        self.game_room.remove_dead()
        alive = self.game_room.alive_players()
        if len(alive) <= 1:
            self.end_game()
            return

        bombed_players = [p.name for p in alive if any(e.__class__.__name__ == "BombEffect" for e in p.effects)]
        if bombed_players:
            logger.info(f"Players with active bomb: {bombed_players}")

        player = self.turn_manager.current_player()
        if not player.is_alive():
            self.turn_manager.next()
            return

        logger.info("----------------------------------------")
        logger.info(f"Turn {self.turn_manager.turn_number + 1}")
        logger.info(f"Current player: {player.name} (life={player.life})")

        # Aplica efeitos de início de turno
        player.on_turn_start()

        # Compra automática de 1 carta
        player.draw_card()

        # Escolhe carta e alvos manualmente
        card, targets = self.choose_card_and_targets(player, alive)

        # Cria ação
        action = player.take_action(card, targets)

        # Executa ação e loga efeitos
        effects = []
        if action and not isinstance(action, PassTurnAction):
            effects = action.execute()

        self.log_action(player, action, effects)

        # Próximo turno
        self.turn_manager.next()
        time.sleep(self.turn_delay)

    def choose_card_and_targets(self, player: Player, alive_players: List[Player]):
        """Manual: lista cartas e permite escolher carta e alvos via CLI"""
        if not player.hand.cards:
            return None, None

        print(f"Your hand: {[card.name for card in player.hand.cards]}")
        while True:
            choice = input("Choose card index to play (or 'pass'): ")
            if choice.lower() == "pass":
                return None, None
            try:
                card_index = int(choice)
                card = player.hand.cards[card_index]
                break
            except (ValueError, IndexError):
                print("Invalid choice, try again.")

        # SelfOnly sempre usa o próprio jogador
        if card.target_rule.__class__.__name__ == "SelfOnly":
            return card, [player]

        # Alvos possíveis para cartas normais
        allow_self = getattr(card.target_rule, "allow_self", False)
        min_targets = getattr(card.target_rule, "min_targets", 1)
        possible_targets = [
            p for p in alive_players
            if (allow_self and p == player) or (not allow_self and p != player)
        ]

        # Seleciona alvos manualmente
        targets = []
        if possible_targets and min_targets > 0:
            print("Choose target(s):")
            for idx, tgt in enumerate(possible_targets):
                print(f"{idx}: {tgt.name} (life={tgt.life})")
            while len(targets) < min_targets:
                try:
                    target_index = int(input("Target index: "))
                    if possible_targets[target_index] not in targets:
                        targets.append(possible_targets[target_index])
                except (ValueError, IndexError):
                    print("Invalid target, try again.")

        return card, targets

    @staticmethod
    def log_action(player: Player, action, effects):
        """Loga ações e efeitos de forma legível"""
        if isinstance(action, PassTurnAction):
            logger.info(f"{player.name} passes the turn")
        elif isinstance(action, PlayCardAction):
            target_names = [t.name for t in action.targets]
            logger.info(f"{player.name} plays {action.card.name} on {target_names}")
            if effects:
                for effect in effects:
                    effect_name = getattr(effect, "name", effect.__class__.__name__)
                    owner = getattr(effect, "owner", None)
                    owner_name = owner.name if owner else "Unknown"
                    logger.info(f"  -> Effect applied: {effect_name} on {owner_name}")

    def end_game(self):
        """Finaliza o jogo e declara o vencedor"""
        self.running = False
        alive = self.game_room.alive_players()
        winner = alive[0].name if alive else "Nobody"
        logger.info(f"=== GAME ENDED === Winner: {winner}")
