from bots import bot_prudent
from bots import bot_bluffeur
from bots import bot_aleatoire
from partie import duel 
from cfr import entrainer
from cfr import strategie_moyenne
from bot_cfr import creer_bot_cfr

#print(duel(bot_bluffeur,bot_prudent,100000))
#print(duel(bot_prudent,bot_aleatoire,100000))
#print(duel(bot_bluffeur,bot_aleatoire,100000))

memoire, cumul, moyenne = entrainer(100000)
moyennes = strategie_moyenne(cumul)
bot =creer_bot_cfr(moyennes)
print(duel(bot,bot_prudent,100000))
print(duel(bot,bot_bluffeur,100000))
print(duel(bot,bot_aleatoire,100000))