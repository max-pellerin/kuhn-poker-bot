import random as rd 
def distribuer ():
    A= ["Valet", "Dame", "Roi"]
    B=rd.sample(["Valet", "Dame", "Roi"],2) # on prend la fonction sample plus que choices car cette dernière selectionne deux éléments distincts quand choies par exemple en prend 2 qui peuvent être identiques
    return B 
for k in range(20):
    print(distribuer())



