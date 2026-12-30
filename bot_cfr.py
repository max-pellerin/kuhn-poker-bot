import random as rd

def creer_bot_cfr(moyennes):
    def bot_cfr(carte, historique):
        clé = str(carte)+historique
        proba_b=moyennes[clé][1]
        if rd.random() < proba_b:
            return "b"
        else:
            return "p"
    return bot_cfr