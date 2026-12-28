def strategie(regrets): #regrets est une liste de deux nombres : le regret de « p » puis celui de « b »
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
