from kuhn import distribuer 
from kuhn import gain
from bots import bot_aleatoire
from bots import bot_prudent
from bots import bot_bluffeur
def jouer_partie(bot1,bot2):
    cartes=distribuer()
    historique =""
    while historique not in ["pbp", "bp", "pp", "bb", "pbb"]:
        if len(historique)%2==0:
            historique+=bot1(cartes[0],historique)
        else :
            historique+=bot2(cartes[1],historique)
    return gain(cartes,historique)

def duel(bot1,bot2,n):
    total = 0 
    for k in range(n):
        if k%2==0: # On alterne l'ordre du jeu pour effacer l'effet de la place et ne garder que le niveau du bot.
            total+=jouer_partie(bot1,bot2)
        else :
            total-=jouer_partie(bot2,bot1) # jouer_partie renvoie le gain du premier joueur. Ce que l'un gagne, l'autre le perd.
    return total/n



