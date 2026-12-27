from bots import bot_prudent
from bots import bot_bluffeur
from bots import bot_aleatoire
from partie import duel 
print(duel(bot_bluffeur,bot_prudent,100000))
print(duel(bot_prudent,bot_aleatoire,100000))
print(duel(bot_bluffeur,bot_aleatoire,100000))