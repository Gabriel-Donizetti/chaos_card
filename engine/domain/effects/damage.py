from engine.domain.effects.effect import Effect

class DamageEffect(Effect):
    def __init__(self, owner, amount: int):
        super().__init__(owner, remaining_turns=1)
        self.amount = amount

    def on_apply(self):
        self.owner.life -= self.amount

    def on_turn_start(self):
        pass

    def on_expire(self):
        pass
