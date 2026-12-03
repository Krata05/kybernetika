nejakej_list = [2, 5, 8, 9, 5, 3, 6, 1, 8]
nejakej_list.append(10)

nejakej_list = nejakej_list + [2,5]

print(nejakej_list)
print(nejakej_list[2])  #toto je cislo
print(nejakej_list[2:5])    #toto je list
print(nejakej_list[2:3]) #toto je taky list



retezec_znaku = "Ahoj Karle, jak se mas?"

print(retezec_znaku[4])


print(12*"*")

zacatek = 0
konec = 0
pole_vysledku = []

while(True):
    for i in range(zacatek, len(retezec_znaku)):
        if retezec_znaku[i] == " ":
            konec = i
            break

    if i == len(retezec_znaku)-1:
        pole_vysledku.append(retezec_znaku[zacatek:])
        break

    pole_vysledku.append(retezec_znaku[zacatek:konec])

    zacatek = konec + 1



print(pole_vysledku)



