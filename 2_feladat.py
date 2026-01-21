"""2. Feladat
A program generáljon 10 darab véletlenszámot [1;3] intervallumon, ezeket tárolja egy listában, a lista tartalmát írja ki a képernyőre! 
A felhasználónak legyen lehetősége megadni egy számot [1;3] intervallumon, és a program törölje ennek a számnak valamennyi előfordulását a listából,
majd írja ki a módosított listát a képernyőre!
"""

import random

random_szamok=[]

for szam in range(10):
    random_szamok.append(random.randint(1, 3))

print(random_szamok)

szam_valasztas = int(input('Írd ide a számot amit ki akarsz törölni ([1;3]): '))

while szam_valasztas in random_szamok:
    random_szamok.remove(szam_valasztas)

print(random_szamok)
