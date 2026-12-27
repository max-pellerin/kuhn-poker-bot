import random as rd 
def bot_aleatoire(carte,historique):
    A=["p", "b"]
    return rd.choice(A)
def bot_prudent(carte,historique):
    if carte == 3 : 
        return "b"
    else:
        return "p"
def bot_bluffeur(carte,historique):
    if historique.endswith("b") == True:
        if carte== 2 or carte==3:
            return "b"
        else:
            return "p"
    else : 
        return "b"

    