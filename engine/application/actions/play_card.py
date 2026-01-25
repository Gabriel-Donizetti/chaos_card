from engine.application.actions.action import Action

class PlayCardAction(Action):
    def __init__(self, player, card, targets):
        super().__init__(player)
        self.card = card
        self.targets = targets

    def execute(self):
        effects = self.card.play(self.player, self.targets)
        return effects
