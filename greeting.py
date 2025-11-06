#Alusta programmi
#Küsi kasutajalt perekonnanime 
#Salvesta väärtus muutujasse Perekonnanimi
#Küsi kasutajalt sugu ("m/n")
#Salvesta vastus muutujasse sugu
#Kui kasutaja valib „m“, väljasta: „Tere, härra [Perekonnanimi]!“
#Kui kasutaja valib „n“, väljasta: „Tere, proua [Perekonnanimi]!“
#Kui kasutaja sisestab midagi muud, väljasta: „Tere tulemast, [Perekonnanimi]! (sugu ei olegi tähtis).“
#Lõpeta programm

Perekonnanimi = input("Sisesta oma perekonnanimi:")
sugu = input("Sisesta oma sugu (m/n):")
if sugu == "m":
    print(f"Tere, härra {Perekonnanimi}!")
elif sugu == "n":
    print(f"Tere, proua {Perekonnanimi}!")
else:
    print(f"Tere tulemast, {Perekonnanimi}! (sugu ei olegi tähtis).")
