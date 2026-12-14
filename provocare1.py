import random
from typing import List


def separator() -> None:
    """Afișează o linie de separare pentru o citire mai clară."""
    print("\n" + "-" * 45 + "\n")


def citeste_alegere(prompt: str, optiuni_valide: List[str]) -> str:
    """
    Citește o alegere de la jucător și o validează.
    Continuă să ceară input până când jucătorul introduce o opțiune validă.
    """
    while True:
        alegere = input(prompt).strip()
        if alegere in optiuni_valide:
            separator()          # ← separator după alegere
            return alegere
        print(f"Alegere invalidă! Opțiuni posibile: {', '.join(optiuni_valide)}")


def afiseaza_titlu(titlu: str) -> None:
    """Afișează un titlu frumos formatat."""
    print("\n" + "=" * 50)
    print(f"  {titlu}")
    print("=" * 50)


def genereaza_cristale(numar: int = 9) -> List[int]:
    """Generează o listă de cristale (numere) aleatorii."""
    return [random.randint(1, 25) for _ in range(numar)]


def provocarea_cristalelor() -> bool:
    """Prima provocare: numere pare ≤ 10."""
    cristale = genereaza_cristale()

    secventa_corecta = [
        numar for numar in cristale
        if numar % 2 == 0 and numar <= 10
    ]

    afiseaza_titlu("PROVOCAREA CRISTALELOR")
    print(f"Cristalele strălucesc în ordinea: {cristale}")
    print("Alege numerele pare care sunt ≤ 10.")
    print("Păstrează ordinea și separă numerele prin spațiu.")

    raspuns = input("Secvența ta: ").strip()
    separator()                  # ← separator după răspuns

    try:
        secventa_jucator = [int(numar) for numar in raspuns.split()]
    except ValueError:
        secventa_jucator = []

    if secventa_jucator == secventa_corecta:
        print("✨ Corect! Ai aprins PRIMUL SIGILIU!")
        return True

    print("❌ Greșit! Secvența corectă era:")
    print(*secventa_corecta)
    print("Cristalele se sparg...")
    return False


def provocarea_oglinzilor() -> bool:
    """A doua provocare: ghicește numărul secret."""
    afiseaza_titlu("PROVOCAREA OGLINZILOR")
    print("Pe Podul Oglinzilor Sonore, o oglindă magică te privește.")
    print("Ea gândește un număr secret între 1 și 10.")
    print("Ai 3 încercări să-l ghicești.")

    numar_secret = random.randint(1, 10)
    incercari = 3

    while incercari > 0:
        try:
            ghicit = int(input(f"\nÎncercare ({incercari} rămase): ").strip())
            separator()          # ← separator după fiecare încercare
        except ValueError:
            print("Te rog introdu un număr valid.")
            continue

        if ghicit == numar_secret:
            print("🔮 Oglinda se luminează! Ai dezlegat al DOILEA SIGILIU!")
            return True
        elif ghicit < numar_secret:
            print("Prea mic...")
        else:
            print("Prea mare...")

        incercari -= 1

    print(f"💔 Ai eșuat. Numărul secret era {numar_secret}.")
    return False


def drumul_spre_podul_oglinzilor(nume: str) -> bool:
<<<<<<< HEAD
    """Etapa 1: Drumul spre Podul Oglinzilor."""
    afiseaza_titlu("DRUMUL SPRE PODUL OGLINZILOR")
=======
   
    print("\n--- DRUMUL SPRE PODUL OGLINZILOR ---")
>>>>>>> 4910de4caf21b520efac5e719a5a13f1873dd922
    print(f"{nume}, ești în apropierea podului unde se află Primul Sigiliu.")
    print("Cum alegi să ajungi la pod?")
    print("1. Urmezi poteca pietruită de pe marginea dealului")
    print("2. Cobori prin desimea pădurii, ghidându-te după sunetul apei")

    alegere = citeste_alegere("> ", ["1", "2"])

    if alegere == "1":
        print("Poteca urcă lin și te scoate direct la capătul podului!")
        return provocarea_cristalelor()

    print("Printre tufișuri dai de o bifurcație:")
    print("1. Sări peste pârâul îngust și tai drumul prin luminiș")
    print("2. Mergi de-a lungul malului alunecos")

    alegere2 = citeste_alegere("> ", ["1", "2"])

    if alegere2 == "2":
        print("Malul a cedat sub picioare și te-ai rătăcit departe de pod.")
        return False

    print("Ai trecut pârâul, dar în luminiș vezi două treceri:")
    print("1. Traversezi puntea suspendată peste râpă")
    print("2. Te cațări pe stânca umedă și abruptă")

    alegere3 = citeste_alegere("> ", ["1", "2"])

    if alegere3 == "1":
        print("Puntea ține și ajungi la Podul Oglinzilor Sonore!")
        return provocarea_cristalelor()
    else:
        print("Nu reușești să urci stânca și nu ajungi la pod.")
        return False


def joaca() -> None:
    """Funcția principală a jocului."""
    afiseaza_titlu("LEGENDA CELOR TREI SIGILII")
    nume = input("Cum te numești, călătorule? ").strip() or "Necunoscutul"
    separator()                  # ← separator după nume

    vieti = 3
    scor = 0

    print(f"Bine ai venit, {nume}! Ai {vieti} vieți.")
    print("Scopul tău: aprinde cele trei sigilii...")

    # --- ETAPA 1 ---
    while vieti > 0:
        if drumul_spre_podul_oglinzilor(nume):
            scor += 100
            print(f"✅ Ai trecut de Etapa 1! Scor actual: {scor}")
            break
        else:
            vieti -= 1
            print(f"💔 Ai pierdut o viață. Vieți rămase: {vieti}")
            if vieti > 0:
                print("Mai încearcă o dată...")
                separator()

    if vieti == 0:
        print("☠️ Ai eșuat în călătorie. Pădurea te-a înghițit...")
        return

    # --- ETAPA 2 ---
    print("\nTe afli acum pe Podul Oglinzilor Sonore...")
    if provocarea_oglinzilor():
        scor += 150
        print(f"✅ Ai trecut de Etapa 2! Scor final: {scor}")
        print("\n🏆 Felicitări! Ai aprins două sigilii.")
        print("Legenda spune că al treilea sigiliu te așteaptă... altădată.")
    else:
        print(f"\n☠️ Oglinzile te-au respins. Călătoria se termină aici.")


if __name__ == "__main__":
    joaca()

## CODUL VECHI
#def provocarea_cristalelor() -> bool:
# cristale = [4, 3, 8, 22, 6, 11, 10, 4, 16]

# secventa_corecta = [
#numar for numar in cristale
#     if numar % 2 == 0 and numar <= 10
#]

#   print("\n--- PROVOCAREA CRISTALELOR ---")
#   print(f"Cristalele strălucesc în ordinea: {cristale}")
#   print("Alege numerele pare care sunt <= 10.")
#   print("Păstrează ordinea și separă numerele prin spațiu.")

#   raspuns = input("Secvența ta: ").strip()

#   try:
#       secventa_jucator = [int(numar) for numar in raspuns.split()]
#   except ValueError:
#       secventa_jucator = []

#   if secventa_jucator == secventa_corecta:
#        print("Corect! Ai aprins PRIMUL SIGILIU!")
#        return True

#    print("Greșit! Secvența corectă era:")
#    print(*secventa_corecta)
#    print("Cristalele se sparg. Reiei etapa!")
#    return False

#def drumul_spre_podul_oglinzilor(nume: str) -> bool:
#    """
#   Etapa 1: Drumul spre Podul Oglinzilor.
#   Returnează True dacă jucătorul ajunge la pod și rezolvă provocarea.
#   """
#    print("\n--- DRUMUL SPRE PODUL OGLINZILOR ---")
#    print(f"{nume}, ești în apropierea podului unde se află Primul Sigiliu.")
#    print("Cum alegi să ajungi la pod?")
#    print("1. Urmezi poteca pietruită de pe marginea dealului")
#    print("2. Cobori prin desimea pădurii, ghidându-te după sunetul apei")

#   alegere = input("> ").strip()
#    if alegere == "1":
#        print("Poteca urcă lin și te scoate direct la capătul podului!")
#       return provocarea_cristalelor()
#    elif alegere == "2":
#       print("Printre tufișuri dai de o bifurcație:")
#       print("1. Sări peste pârâul îngust și tai drumul prin luminiș") 
#      print("2. Mergi de-a lungul malului alunecos")

#        alegere2 = input("> ").strip()

#        if alegere2 != "1":
#            if alegere2 == "2":
#                print("Malul a cedat sub picioare și te-ai rătăcit departe de pod.")
#            else:
#                print("Ai ezitat prea mult și te-ai rătăcit.")

#            print("Reiei provocarea de la început!")
#            return False

#        print("Ai trecut pârâul, dar în luminiș vezi două treceri:")
#        print("1. Traversezi puntea suspendată peste râpă")
#        print("2. Te cațări pe stânca umedă și abruptă")

#        alegere3 = input("> ").strip()

#        if alegere3 == "1":
#            print("Puntea ține și ajungi la Podul Oglinzilor Sonore!")
#            return provocarea_cristalelor()
#        else:
#            print("Nu reușești să urci stânca și nu ajungi la pod.")
#            print("Reiei provocarea de la început!")
#            return False

#    else:
#        print("Ai ezitat prea mult și te-ai rătăcit.")
#        print("Reiei provocarea de la început!")
#        return False


# bazaif __name__ == "__main__":
#    nume_jucator = input("Cum te numești? ").strip()

#    while True:
#        succes = drumul_spre_podul_oglinzilor(nume_jucator)

#        if succes:
#            print("\nAi trecut de această etapă!")
#            break

#        print("\nMai încearcă o dată!\n")