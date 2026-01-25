from engine.domain.costs.cost import Cost

class LifeCost(Cost):
    def __init__(self, amount: int):
        self.amount = amount

    def can_pay(self, player) -> bool:
        return player.life > self.amount

    def pay(self, player):
        player.life -= self.amount
