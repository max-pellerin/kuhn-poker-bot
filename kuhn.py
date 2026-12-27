import random as rd 
def distribuer ():
    A= ["1", "2", "3"] # 1 = Valet, 2 = Dame, 3 = Roi : des nombres pour pouvoir comparer les cartes
    B=rd.sample(A,2) # sample tire sans remise : les deux cartes sont toujours différentes (choices pourrait tirer deux fois la même)
    return B 
def gain(cartes, historique):
    joueur1 = cartes[0]
    joueur2 = cartes[1]
    if historique == "pbp":
        return -1 
    elif historique == "bp":
        return 1 
    elif historique == "pp":
        if max(joueur1,joueur2)==joueur1:
            return 1 
        else:
            return -1
    elif historique =="bb" or historique == "pbb":
        if max(joueur1,joueur2)==joueur1:
            return 2 
        else:
            return -2

