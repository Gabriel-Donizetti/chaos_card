from engine.domain.effects.effect import Effect

class BombEffect(Effect):
    def on_apply(self):
        pass

    def on_turn_start(self):
        if self.remaining_turns == 1:
            self.owner.life = 0

    def on_expire(self):
        pass
