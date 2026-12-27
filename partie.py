from kuhn import distribuer 
from kuhn import gain
import statistics as st
import math as m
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
    gains = []
    for k in range(n):
        if k%2==0: # On alterne l'ordre du jeu pour effacer l'effet de la place et ne garder que le niveau du bot.
            gains.append(jouer_partie(bot1,bot2))
        else :
            gains.append(-jouer_partie(bot2,bot1)) # jouer_partie renvoie le gain du premier joueur. Ce que l'un gagne, l'autre le perd.
    moyenne=st.mean(gains)
    ecart_type=st.stdev(gains)
    marge=1.96*ecart_type/m.sqrt(n) # Marge d'erreur à 95 % : dans environ 95 % des lancements, la vraie valeur est à moins de cette distance de la moyenne.
    return moyenne, marge



