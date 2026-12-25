def resolve(kursinput):
    subjects = {
        1: "Deutsch", 2: "Mathe", 3: "Englisch", 4: "Biologie", 5: "Physik",
        6: "Chemie", 7: "Latein", 8: "Französisch", 9: "Chinesisch", 10: "Musik",
        11: "Bildende Kunst", 12: "Politikwissenschaften", 13: "Geschichte",
        14: "Geografie", 15: "Wirtschaftswissenschaften", 16: "Philosophie", 17: "Informatik"
    }
    return subjects.get(kursinput, "Ungültige Eingabe")  

print()
print()
print()
print("Herzlich willkommen zum Kurswahlhelfer hier stellen wir dir deinen Abi Plan fürs Humboldt zusammen!")
print("Als erstes dein erster Leistungskurs.")
print()
print()
print()

Lk1 = int(input("1. Leistungskurs: Du hast die wahl zwischen Deutsch(1), Mathe(2), Englisch(3), Biologie(4), Physik(5), \nChemie(6), Latein(7), Französisch(8) und Chinesisch(9) Wähle eine Nummer:   "))
print()
print()
print()
Lk2 = int(input("2. Leistungskurs: Du hast die wahl zwischen Deutsch(1), Mathe(2), Englisch(3), Biologie(4), Physik(5), \nChemie(6), Latein(7), Französisch(8), Chinesisch(9), Musik(10), Bildende Kunst(11), Politikwissenschaften(12), Geschichte(13), \nGeografie(14), Wirtschaftswissenschaften(15), Philosophie(16), Informatik(17)  Wähle eine Nummer:   "))
print()
print()
print()

Lk1 = resolve(Lk1)
Lk2 = resolve(Lk2)

print(f"Deine Kurse sind {Lk1} und {Lk2}")
