from kuhn import distribuer 
from kuhn import gain
from bots import bot_aleatoire
def jouer_partie(bot1,bot2):
    cartes=distribuer()
    historique =""
    while historique not in ["pbp", "bp", "pp", "bb", "pbb"]:
        if len(historique)%2==0:
            historique+=bot1(cartes[0],historique)
        else :
            historique+=bot2(cartes[1],historique)
    return gain(cartes,historique)


