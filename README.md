# Un programme peut-il apprendre seul à bluffer ?

Un programme en Python qui apprend à jouer au poker de Kuhn, un poker réduit à trois cartes. On ne lui donne que les règles : il joue contre lui-même et découvre seul quand bluffer, grâce à l'algorithme CFR (*Counterfactual Regret Minimization*).

**[Lire le rapport complet (PDF, 4 pages)](rapport.pdf)**

## Résultats

**Il retrouve le gain prévu par la théorie.** Après 100 000 tours d'entraînement, le joueur 1 gagne en moyenne −0,05555 jeton par partie. La valeur théorique est −1/18, soit −0,05556.

![Gain moyen du joueur 1 au fil de l'entraînement](convergence.png)

**Il bluffe à la bonne fréquence.** Quand il parle en premier, il mise 22 % du temps avec le Valet (un bluff) et 66 % du temps avec le Roi. C'est le rapport prévu par la théorie : un bluff pour trois mises avec le Roi.

![Fréquence de mise avec le Valet et avec le Roi](bluff.png)

**Il bat le joueur aléatoire et le bluffeur.** Chaque duel compte 100 000 parties, et chaque joueur commence une partie sur deux.

| Adversaire | Gain moyen (jetons par partie) | Marge d'erreur à 95 % |
|---|---|---|
| Aléatoire : joue au hasard | 0,143 | ± 0,009 |
| Bluffeur : mise dès qu'il le peut | 0,056 | ± 0,010 |
| Prudent : ne met un jeton qu'avec le Roi | −0,005 | ± 0,007 |

Contre le joueur prudent, l'écart est plus petit que la marge d'erreur : on ne peut pas dire qui a l'avantage.

## Les règles

- Chaque joueur met un jeton, puis reçoit une carte parmi trois : Valet, Dame, Roi.
- Le joueur 1 passe ou mise un jeton de plus, puis le joueur 2 répond.
- Face à une mise, on suit en ajoutant un jeton, ou on se couche et on perd son jeton de départ.
- Si personne ne se couche, la plus haute carte l'emporte.

## Comment le programme apprend

1. Il joue les deux places et essaie toutes les actions possibles.
2. Pour chaque action, il calcule un regret : ce qu'elle aurait rapporté de plus que son gain moyen.
3. Il joue ensuite plus souvent les actions dont le regret total est élevé.
4. Sa stratégie finale est la moyenne de toutes celles qu'il a jouées, car c'est elle qui se rapproche de la stratégie optimale.

## Lancer le projet

Il faut Python 3, matplotlib et pytest :

```bash
git clone https://github.com/max-pellerin/kuhn-poker-bot.git
cd kuhn-poker-bot
python3 -m pip install matplotlib pytest
```

Puis :

```bash
python3 resultats.py     # fait jouer les duels et affiche les gains
python3 graphiques.py    # entraîne le programme et crée les deux graphiques
python3 -m pytest        # lance les tests
```

## Organisation du code

| Fichier | Rôle |
|---|---|
| `kuhn.py` | Les règles : distribuer les cartes, calculer le gain |
| `bots.py` | Les trois joueurs simples |
| `partie.py` | Jouer une partie, organiser un duel et calculer la marge d'erreur |
| `cfr.py` | L'apprentissage par le regret et le calcul du gain exact |
| `bot_cfr.py` | Le joueur qui utilise la stratégie apprise |
| `resultats.py` | Les duels |
| `graphiques.py` | Les deux graphiques |
| `test_*.py` | Les tests automatiques |

## Limites

- Ce poker n'a que 12 situations de décision. Un vrai poker en a beaucoup trop pour les examiner toutes à chaque tour.
- Le programme ne s'adapte pas à son adversaire : contre le joueur aléatoire, le bluffeur gagne trois fois plus que lui (0,455 jeton par partie).

## Références

- Kuhn, H. W. (1950). « A simplified two-person poker ». *Contributions to the Theory of Games*, vol. 1.
- Zinkevich, M., Johanson, M., Bowling, M. et Piccione, C. (2007). « Regret minimization in games with incomplete information ». *Advances in Neural Information Processing Systems*, vol. 20.

---

Max Pellerin, élève ingénieur à l'ENSAE
