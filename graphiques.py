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
    bluffs.append(strat_moyenne["1"][1]) 
    rois.append(strat_moyenne["3"][1])

plt.figure()
plt.plot(nbr_tours,gains,label="Stratégie apprise")
plt.axhline(-1/18, linestyle="--",  label="Valeur théorique (-1/18)")
plt.xscale("log")
plt.xlabel("Tours d'entraînement")
plt.ylabel("Gain moyen du joueur 1")
plt.legend()
plt.savefig("convergence.png")

plt.figure()
plt.plot(nbr_tours,bluffs,label="Valet (bluff)")
plt.plot(nbr_tours,rois,label="Roi")
plt.xscale("log")
plt.xlabel("Tours d'entraînement")
plt.ylabel("Fréquence de mise")
plt.legend()
plt.savefig("bluff.png")

