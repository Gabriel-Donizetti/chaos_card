from engine.domain.cards.types.antidote import AntidoteCard
from engine.domain.cards.types.poison import PoisonCard
from engine.domain.player.player import Player
from engine.application.actions.play_card import PlayCardAction
from engine.domain.effects.poison import PoisonEffect

def test_poison_then_antidote():
    alice = Player("Alice", life=10)
    bob = Player("Bob", life=10)

    poison = PoisonCard(turns=2, damage=1)
    antidote = AntidoteCard()

    # Alice envenena Bob
    action_poison = PlayCardAction(
        player=alice,
        card=poison,
        targets=[bob]
    )
    action_poison.execute()

    assert any(isinstance(e, PoisonEffect) for e in bob.effects)

    # Alice usa antídoto em Bob
    action_antidote = PlayCardAction(
        player=alice,
        card=antidote,
        targets=[bob]
    )
    action_antidote.execute()

    assert not any(isinstance(e, PoisonEffect) for e in bob.effects)
