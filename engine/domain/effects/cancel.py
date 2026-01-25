from engine.domain.effects.effect import Effect

class CancelEffect(Effect):
    def __init__(self, owner, effect_type):
        super().__init__(owner, remaining_turns=1)
        self.effect_type = effect_type

    def on_apply(self):
        for effect in self.owner.effects[:]:
            if isinstance(effect, self.effect_type) and effect.can_be_removed():
                self.owner.remove_effect(effect)

    def on_turn_start(self):
        pass

    def on_expire(self):
        pass
