import itertools
import datas
from random import Random

participantsrng = Random(67)
bansrng = Random(69)

combos = list(itertools.combinations(range(0, len(datas.PARTICIPANTS)), 5))
participantsrng.shuffle(combos)

dayssepr = [1, 8, 15]
f = open("combos.txt", "w")
combonum = 0
for combo in combos:
    bankillerix = bansrng.randint(0, len(datas.KILLERS)-1)
    bansurvivorix = bansrng.randint(0, len(datas.SURVIVORS)-1)
    combonum += 1
    if combonum in dayssepr:
        f.write(f"\nDAY {1+dayssepr.index(combonum)}\n\n")
    matchcombo = datas.MatchCombo(list(combo), combonum, bankillerix, bansurvivorix)
    f.write(repr(matchcombo)+"\n")
f.close()