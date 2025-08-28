#Kirjoita ohjelma, joka kysyy käyttäjältä lukuja siihen saakka,
# kunnes tämä syöttää tyhjän merkkijonon lopetusmerkiksi.
# Lopuksi ohjelma tulostaa saaduista luvuista viisi suurinta
# suuruusjärjestyksessä suurimmasta alkaen.
# Vihje:listan alkioiden lajittelujärjestyksen voi kääntää
# antamalla sort-metodille argumentiksi reverse=True.

#luodaan tyhjä lista, johon lisätään luvut yksitellen
luvut =[]
#lisätään luvut listaan yksitellen

while True:
    lista = input("Anna luku: ")
    if lista == "":
     break
    luku = int(lista)
    luvut.append(luku)

#lajitellaan suuruusjärjestykseen:
luvut.sort(reverse=True)

print("viisi suurinta lukua: ")
for luku in luvut[:5]:
    print(luku)