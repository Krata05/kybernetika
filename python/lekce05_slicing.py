# Seznam deseti čísel, se kterým budeme pracovat.
moje_pole = [1,2,3,4,5,6,7,8,9,10]


# Projdeme všechny možné začátky dvojic.
# Slicing [i:i+2] vybere prvek na pozici i a následující prvek.
# Protože se i zvyšuje po jedné, dvojice se překrývají:
# [1, 2], [2, 3], [3, 4], ...
for i in range(len(moje_pole)-1):
    print(moje_pole[i:i+2])


# Opět vypisujeme dvojice, ale tentokrát se i zvyšuje po dvou.
# Dvojice se proto nepřekrývají:
# [1, 2], [3, 4], [5, 6], ...
for i in range(0,len(moje_pole)-1, 2):
    print(moje_pole[i:i+2])

# // znamená celočíselné dělení.
# Len seznamu vydělíme dvěma, abychom získali počet dvojic.
# Dvojice začínají na indexech 0, 2, 4, 6 a 8.
for i in range(0, len(moje_pole)//2):  #//     celociselne deleni
    # Vypíšeme hodnotu i a hranice části seznamu, kterou vybereme.
    print(i, 2*i, 2*i+2)
    # Vybereme vždy dva prvky: od indexu 2*i do indexu 2*i+2.
    print(moje_pole[2*i:2*i+2])

# Sem budeme ukládat součty jednotlivých trojic.
pole_souctu = []

# Rozdělíme seznam na trojice.
# Protože má seznam délku 10, zpracují se první tři celé trojice.
for i in range(0, len(moje_pole)//3):
    # Vybereme trojici na indexech 0–2, potom 3–5 a potom 6–8.
    print(moje_pole[3*i:3*i+3])

    # Spočítáme součet prvků trojice.
    # Poznámka: druhý prvek je zde omylem přičtený dvakrát.
    soucet = moje_pole[3*i] + moje_pole[3*i + 1] + moje_pole[3*i + 1]
    print(soucet)

    # Přidáme vypočítaný součet do nového seznamu.
    pole_souctu.append(soucet)

# Vypíšeme seznam součtů jednotlivých trojic.
print(pole_souctu)

# Začneme s celkovým součtem nastaveným na nulu.
soucet_souctu = 0

# Projdeme všechny uložené součty a postupně je sečteme.
for i in range(0,len(pole_souctu)):
    soucet_souctu = soucet_souctu + pole_souctu[i]

# Vypíšeme celkový součet.
print(soucet_souctu)


# Prvních pět prvků seznamu (indexy 0 až 4).
print(moje_pole[:5])
# Všechny prvky od indexu 5 až do konce.
print(moje_pole[5:])
# Kopie celého seznamu.
print(moje_pole[:])
# Prvních pět prvků, ale každý druhý: 1, 3, 5.
print(moje_pole[:5:2])
# Při záporném kroku procházíme seznam zprava doleva.
print(moje_pole[:5:-2])
# Celý seznam pozpátku; krok -1 znamená postup o jeden prvek zpět.
print(moje_pole[::-1])