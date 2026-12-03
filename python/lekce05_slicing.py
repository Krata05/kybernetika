moje_pole = [1,2,3,4,5,6,7,8,9,10]


for i in range(len(moje_pole)-1):
    print(moje_pole[i:i+2])


for i in range(0,len(moje_pole)-1, 2):
    print(moje_pole[i:i+2])

for i in range(0, len(moje_pole)//2):  #//     celociselne deleni
    print(i, 2*i, 2*i+2)
    print(moje_pole[2*i:2*i+2])

pole_souctu = []
for i in range(0, len(moje_pole)//3):
    print(moje_pole[3*i:3*i+3])
    soucet = moje_pole[3*i] + moje_pole[3*i + 1] + moje_pole[3*i + 1]
    print(soucet)
    pole_souctu.append(soucet)

print(pole_souctu)
soucet_souctu = 0
for i in range(0,len(pole_souctu)):
    soucet_souctu = soucet_souctu + pole_souctu[i]
print(soucet_souctu)



print(moje_pole[:5])
print(moje_pole[5:])
print(moje_pole[:])
print(moje_pole[:5:2])
print(moje_pole[:5:-2])
print(moje_pole[::-1])
    