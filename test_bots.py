from bots import bot_bluffeur
from bots import bot_prudent
def test_bot_prudent():
    assert bot_prudent(3,"") == "b"
    assert bot_prudent(2,"") == "p"
    assert bot_prudent(1,"") == "p"
    assert bot_prudent(3,"b") == "b"
    assert bot_prudent(2,"b") == "p"
    assert bot_prudent(1,"b") == "p"
def test_bot_bluffeur():
    assert bot_bluffeur(2,"b") == "b"
    assert bot_bluffeur(3,"b") == "b"
    assert bot_bluffeur(1,"b") == "p"
    assert bot_bluffeur(1,"") == "b"
    assert bot_bluffeur(1,"pb") == "p"


# "python3 -m pytest" écrit dans le terminal permet de faire le contrôle des tests
