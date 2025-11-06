#Alusta programmi
#Lisa eesmärk juua 2 liitrit vett päevas
#Küsi kasutajalt "Mitu klaasi vett oled joonud?"
#Arvuta, kui palju vett on kasutaja joonud
#Arvuta mitu protsenti päevasest kogusest kasutaja on joonud
#Kui protsent on väiksem kui 50, väljasta: „Joo rohkem vett, keha vajab seda!“
#Kui protsent on väiksem kui 100, väljasta: „Tubli, jätka samas vaimus!“
#Kui protsent on suurem või võrdne kui 100, väljasta: „Suurepärane, oled oma päevase eesmärgi täitnud!“ 
#Lõpeta programm

eesmärk = 2000
klaasid = int(input("Mitu klaasi vett oled täna joonud?"))
ml = klaasid*250
percent = (ml/eesmärk) * 100

print(f"{percent}%")

if percent <50:
    print("Joo rohkem vett, keha vajab seda!")
elif percent < 100:
    print("Tubli, jätka samas vaimus!")
else:
    print("Suurepärane, oled oma päevase eesmärgi täitnud!")