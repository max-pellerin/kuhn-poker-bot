from cfr import entrainer, strategie_moyenne, gain_exact
import matplotlib.pyplot as plt

nbr_tours = [1, 3, 10, 30, 100, 300, 1000, 3000, 10000, 30000, 100000]
gains=[]
bluffs=[]
rois=[]
for k in nbr_tours:
    memoire, cumul, moyenneb = entrainer(k)
    strat_moyenne= strategie_moyenne(cumul)
    gains.append(gain_exact(strat_moyenne))
    bluffs.append(100*strat_moyenne["1"][1]) 
    rois.append(100*strat_moyenne["3"][1])

plt.figure(figsize=(8, 4))
plt.plot(nbr_tours,gains,marker="o",label="Stratégie apprise")
plt.axhline(-1/18,color="gray", linestyle="--",  label="Valeur théorique (-1/18)")
plt.xscale("log")
plt.xlabel("Tours d'entraînement (échelle logarithmique)")
plt.ylabel("Gain moyen du joueur 1 (jetons)")
plt.grid(axis="y", alpha=0.3)
plt.legend()
plt.savefig("convergence.png", dpi=200, bbox_inches="tight")

plt.figure(figsize=(8, 4))
plt.plot(nbr_tours,bluffs,marker="s",label="Valet (bluff)")
plt.plot(nbr_tours,rois,marker="o",label="Roi")
plt.xscale("log")
plt.ylim(0, 100)
plt.xlabel("Tours d'entraînement (échelle logarithmique)")
plt.ylabel("Fréquence de mise (%)")
plt.grid(axis="y", alpha=0.3)
plt.legend()
plt.savefig("bluff.png", dpi=200, bbox_inches="tight")

