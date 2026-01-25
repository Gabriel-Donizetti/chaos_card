from engine.domain.costs.cost import Cost

class NoCost(Cost):
    def can_pay(self, player) -> bool:
        return True

    def pay(self, player):
        pass
