import random


lkm = int(input("Kuinka monta noppaa heitetään? "))

#Heitetään annettu määrä noppia, ja summataan silmäluvut:
summa = 0
for i in range(lkm):
    silmäluku = random.randint(1,6)
    summa += silmäluku


#Tulostetaan summatut luvut:
print(f"Summa = {summa}")