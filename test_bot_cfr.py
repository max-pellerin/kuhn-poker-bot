from bot_cfr import creer_bot_cfr

def test_bot_cfr():
    bot = creer_bot_cfr({"3b": [0, 1], "1b": [1, 0]})
    assert bot(3, "b") == "b"
    assert bot(1, "b") == "p"

# "python3 -m pytest" écrit dans le terminal permet de faire le contrôle des tests
