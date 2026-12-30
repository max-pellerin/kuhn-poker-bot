from kuhn import gain


def strategie(regrets): # regrets est une liste de deux nombres : le regret de « p » puis celui de « b »
    regret0=regrets[0] # création de variables locales pour ne pas effacer la mémoire du regret qui se fait au fil des parties
    regret1=regrets[1]
    if regret0 < 0: 
        regret0=0
    if regret1 < 0:
            regret1=0
    somme=regret1 + regret0
    if somme >0:
         return regret0/somme, regret1/somme
    else :
        return 0.5, 0.5
# Ne pas toujours choisir l'action au plus grand regret : sinon le bot serait prévisible et l'adversaire en profiterait
# Exemple : le joueur 2 a la Dame et le joueur 1 a misé (clé "2b"). Avec les regrets [2, 1], on obtient (0.67, 0.33) : il suit 1 fois sur 3

def valeur(cartes,historique,memoire):
    if historique in ["pbp", "bp", "pp", "bb", "pbb"]:
        return gain(cartes,historique)
    if len(historique)%2==0:
        joueur=cartes[0]
    else:
        joueur=cartes[1]
    clé= str(joueur) + historique # décrit ce qu'il voit : sa carte et l'historique
    probabilités = strategie(memoire.get(clé,[0, 0])) # méthode permettant de chercher la valeur associée à une clé dans un dictionnaire et de renvoyer une solution de secours si elle n'existe pas
    valeur_p=valeur(cartes,historique + "p",memoire) # le gain moyen du joueur 1 si celui dont c'est le tour joue « p »
    valeur_b=valeur(cartes,historique + "b",memoire) # le gain moyen du joueur 1 si celui dont c'est le tour joue « b »
    return valeur_p*probabilités[0] + valeur_b*probabilités[1]

# valeur renvoie le gain moyen du joueur 1 en connaissant les deux cartes comme un arbitre
# Le joueur ne triche pas car strategie calcule ses probabilités uniquement à partir des regrets de sa situation (la clé : sa carte et l'historique). Les deux cartes ne servent qu'à calculer le gain.
# On parle de moyenne car les actions à venir sont incertaines : chacun joue « p » ou « b » avec une certaine probabilité.

def cfr(cartes,historique,memoire,proba1,proba2,cumul): #proba1 est la probabilité que le joueur 1 avait de choisir l'action qu'il a réalisé en fonction de sa stratégie et donc notamment les regrets
    if historique in ["pbp", "bp", "pp", "bb", "pbb"]: 
        return gain(cartes,historique)
    if len(historique)%2==0:
        joueur=cartes[0]
    else:
        joueur=cartes[1]
    cle= str(joueur) + historique # décrit ce qu'il voit : sa carte et l'historique
    probabilités = strategie(memoire.get(cle,[0, 0])) # méthode permettant de chercher la valeur associée à une clé dans un dictionnaire et de renvoyer une solution de secours si elle n'existe pas 
    if cle not in cumul :
            cumul[cle]=[0, 0]
    if joueur == cartes[0]:
        cumul[cle][0] += proba1 * probabilités[0]
        cumul[cle][1] += proba1 * probabilités[1]
        valeur_p = cfr(cartes, historique + "p", memoire, proba1 * probabilités[0], proba2,cumul)  # le gain moyen du joueur 1 si celui dont c'est le tour joue « p »
        valeur_b = cfr(cartes, historique + "b", memoire, proba1 * probabilités[1], proba2,cumul)  # le gain moyen du joueur 1 si celui dont c'est le tour joue « b »
    else :
        cumul[cle][0] += proba2 * probabilités[0]
        cumul[cle][1] += proba2 * probabilités[1]
        valeur_p = cfr(cartes, historique + "p", memoire, proba1, proba2 * probabilités[0],cumul)
        valeur_b = cfr(cartes, historique + "b", memoire, proba1, proba2 * probabilités[1],cumul)
    moyenne= valeur_p*probabilités[0] + valeur_b*probabilités[1]
    if joueur == cartes[0]:
        regret_p = (valeur_p - moyenne)*proba2
        regret_b = (valeur_b - moyenne)*proba2
    else :
        regret_p = (-valeur_p + moyenne)*proba1
        regret_b = (-valeur_b + moyenne)*proba1
    if cle not in memoire :
        memoire[cle]=[0, 0]
    memoire[cle][0]+=regret_p
    memoire[cle][1]+=regret_b
    return moyenne

# valeur renvoie le gain moyen du joueur 1 en connaissant les deux cartes comme un arbitre
# Le joueur ne triche pas car strategie calcule ses probabilités uniquement à partir des regrets de sa situation (la clé : sa carte et l'historique). Les deux cartes ne servent qu'à calculer le gain.
# On parle de moyenne car les actions à venir sont incertaines : chacun joue « p » ou « b » avec une certaine probabilité.

def entrainer(n):
    memoire = {}
    cumul = {}
    total = 0
    distributions = [[1, 2], [1, 3], [2, 1], [2, 3], [3, 1], [3, 2]]
    for k in range(n):
        for cartes in distributions:
            total += cfr(cartes, "", memoire, 1, 1, cumul)
    return memoire, cumul, total/(6*n)


def strategie_moyenne(cumul):
    resultat = {}
    for cle in cumul:
        somme = cumul[cle][0] + cumul[cle][1]
        resultat[cle] = [cumul[cle][0]/somme, cumul[cle][1]/somme]
    return resultat



