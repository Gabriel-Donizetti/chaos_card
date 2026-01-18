class PlayCardAction:
    def __init__(self, player, card, targets):
        self.player = player
        self.card = card
        self.targets = targets

    def execute(self):
        effects = self.card.play(self.player, self.targets)

        for effect in effects:
            effect.owner.add_effect(effect)
