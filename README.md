# Bot de poker de Kuhn

Un bot en Python qui apprend seul à jouer au poker de Kuhn, une version
simplifiée du poker à 3 cartes et 2 joueurs. Il part d'un jeu au hasard,
joue contre lui-même et ajuste sa stratégie avec l'algorithme CFR
(*counterfactual regret minimization*, ou minimisation du regret).

## Objectif

Prendre de bonnes décisions avec une information incomplète : quand miser,
quand suivre et quand bluffer, sans connaître la carte de l'adversaire.

La solution exacte du jeu est connue, ce qui permet de vérifier le résultat :
entre deux joueurs parfaits, le joueur 1 perd en moyenne 1/18 de jeton
par partie (environ -0,056).
