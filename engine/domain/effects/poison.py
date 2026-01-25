from engine.domain.effects.effect import Effect

class PoisonEffect(Effect):
    def __init__(self, owner, remaining_turns: int, damage: int):
        super().__init__(owner, remaining_turns)
        self.damage = damage

    def on_apply(self):
        pass

    def on_turn_start(self):
        self.owner.life -= self.damage

    def on_expire(self):
        pass
