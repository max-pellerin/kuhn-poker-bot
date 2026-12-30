from kuhn import gain


def strategie(regrets): # regrets est une liste de deux nombres : le regret de « p » puis celui de « b »
    regret0=regrets[0] # création de variables locales pour ne pas effacer la mémoire du regret qui se fait au fil des parties
    regret1=regrets[1]
    if regret0 < 0:
        regret0=0
    if regret1 < 0:
        regret1=0
    somme=regret1 + regret0
    # Ne pas toujours choisir l'action au plus grand regret : sinon le bot serait prévisible et l'adversaire en profiterait.
    if somme >0:
        return regret0/somme, regret1/somme
    else :
        return 0.5, 0.5


# valeur renvoie le gain moyen du joueur 1, en connaissant les deux cartes, comme un arbitre.
# Le joueur ne triche pas : strategie calcule ses probabilités uniquement à partir des regrets de sa situation (la clé : sa carte et l'historique). Les deux cartes ne servent qu'à calculer le gain.
# On parle de moyenne car les actions à venir sont incertaines : chacun joue « p » ou « b » avec une certaine probabilité.
def valeur(cartes,historique,memoire):
    if historique in ["pbp", "bp", "pp", "bb", "pbb"]:
        return gain(cartes,historique)
    if len(historique)%2==0:
        joueur=cartes[0]
    else:
        joueur=cartes[1]
    cle= str(joueur) + historique # décrit ce qu'il voit : sa carte et l'historique
    probabilités = strategie(memoire.get(cle,[0, 0])) # get renvoie [0, 0] si la situation n'a jamais été rencontrée
    valeur_p=valeur(cartes,historique + "p",memoire) # le gain moyen du joueur 1 si celui dont c'est le tour joue « p »
    valeur_b=valeur(cartes,historique + "b",memoire) # le gain moyen du joueur 1 si celui dont c'est le tour joue « b »
    return valeur_p*probabilités[0] + valeur_b*probabilités[1]


# cfr fait le même calcul que valeur, mais ajoute en plus les regrets de chaque situation à la mémoire : c'est l'apprentissage.
# proba1 et proba2 : probabilité que chaque joueur ait joué les actions de l'historique, avec la carte qu'il a (1 au début de la partie).
# cumul : somme des stratégies jouées, qui servira à calculer la stratégie moyenne.
def cfr(cartes,historique,memoire,proba1,proba2,cumul):
    if historique in ["pbp", "bp", "pp", "bb", "pbb"]:
        return gain(cartes,historique)
    if len(historique)%2==0:
        joueur=cartes[0]
    else:
        joueur=cartes[1]
    cle= str(joueur) + historique
    probabilités = strategie(memoire.get(cle,[0, 0]))
    if cle not in cumul :
        cumul[cle]=[0, 0]
    # seule la probabilité de celui qui joue est multipliée
    if joueur == cartes[0]:
        cumul[cle][0] += proba1 * probabilités[0]
        cumul[cle][1] += proba1 * probabilités[1]
        valeur_p = cfr(cartes, historique + "p", memoire, proba1 * probabilités[0], proba2, cumul)
        valeur_b = cfr(cartes, historique + "b", memoire, proba1 * probabilités[1], proba2, cumul)
    else :
        cumul[cle][0] += proba2 * probabilités[0]
        cumul[cle][1] += proba2 * probabilités[1]
        valeur_p = cfr(cartes, historique + "p", memoire, proba1, proba2 * probabilités[0], cumul)
        valeur_b = cfr(cartes, historique + "b", memoire, proba1, proba2 * probabilités[1], cumul)
    moyenne= valeur_p*probabilités[0] + valeur_b*probabilités[1]
    # On pondère par la probabilité de l'adversaire : elle dit à quel point sa carte est plausible, vu ce qu'il a joué.
    # Pour le joueur 2, le signe est inversé, car valeur_p, valeur_b et moyenne sont des gains du joueur 1.
    if joueur == cartes[0]:
        regret_p = (valeur_p - moyenne)*proba2
        regret_b = (valeur_b - moyenne)*proba2
    else :
        regret_p = (-valeur_p + moyenne)*proba1
        regret_b = (-valeur_b + moyenne)*proba1
    if cle not in memoire :
        memoire[cle]=[0, 0]
    # Les regrets se cumulent d'une partie à l'autre.
    memoire[cle][0]+=regret_p
    memoire[cle][1]+=regret_b
    return moyenne


# On passe en revue les 6 distributions à chaque tour, au lieu de tirer les cartes au hasard.
distributions = [[1, 2], [1, 3], [2, 1], [2, 3], [3, 1], [3, 2]]


def entrainer(n):
    memoire = {}
    cumul = {}
    total = 0
    for k in range(n):
        for cartes in distributions:
            total += cfr(cartes, "", memoire, 1, 1, cumul)
    return memoire, cumul, total/(6*n)


# La dernière stratégie oscille : c'est la moyenne de toutes les stratégies jouées qui s'approche de la solution.
def strategie_moyenne(cumul):
    resultat = {}
    for cle in cumul:
        somme = cumul[cle][0] + cumul[cle][1]
        resultat[cle] = [cumul[cle][0]/somme, cumul[cle][1]/somme]
    return resultat


# Gain moyen du joueur 1 quand les deux joueurs suivent cette stratégie, calculé exactement sur les 6 distributions.
# strategie laisse des probabilités inchangées (leur somme vaut 1), donc on peut les donner à valeur à la place des regrets.
def gain_exact(moyennes):
    total = 0
    for cartes in distributions:
        total += valeur(cartes, "", moyennes)
    return total/6

