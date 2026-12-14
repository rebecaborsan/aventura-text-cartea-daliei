def provocarea_cristalelor() -> bool:
    cristale = [4, 3, 8, 22, 6, 11, 10, 4, 16]

    secventa_corecta = [
        numar for numar in cristale
        if numar % 2 == 0 and numar <= 10
    ]

    print("\n--- PROVOCAREA CRISTALELOR ---")
    print(f"Cristalele strălucesc în ordinea: {cristale}")
    print("Alege numerele pare care sunt <= 10.")
    print("Păstrează ordinea și separă numerele prin spațiu.")

    raspuns = input("Secvența ta: ").strip()

    try:
        secventa_jucator = [int(numar) for numar in raspuns.split()]
    except ValueError:
        secventa_jucator = []

    if secventa_jucator == secventa_corecta:
        print("Corect! Ai aprins PRIMUL SIGILIU!")
        return True

    print("Greșit! Secvența corectă era:")
    print(*secventa_corecta)
    print("Cristalele se sparg. Reiei etapa!")
    return False

def drumul_spre_podul_oglinzilor(nume: str) -> bool:
    """
    Etapa 1: Drumul spre Podul Oglinzilor.
    Returnează True dacă jucătorul ajunge la pod și rezolvă provocarea.
    """
    print("\n--- DRUMUL SPRE PODUL OGLINZILOR ---")
    print(f"{nume}, ești în apropierea podului unde se află Primul Sigiliu.")
    print("Cum alegi să ajungi la pod?")
    print("1. Urmezi poteca pietruită de pe marginea dealului")
    print("2. Cobori prin desimea pădurii, ghidându-te după sunetul apei")

    alegere = input("> ").strip()
    if alegere == "1":
        print("Poteca urcă lin și te scoate direct la capătul podului!")
        return provocarea_cristalelor()
    elif alegere == "2":
        print("Printre tufișuri dai de o bifurcație:")
        print("1. Sări peste pârâul îngust și tai drumul prin luminiș")
        print("2. Mergi de-a lungul malului alunecos")

        alegere2 = input("> ").strip()

        if alegere2 != "1":
            if alegere2 == "2":
                print("Malul a cedat sub picioare și te-ai rătăcit departe de pod.")
            else:
                print("Ai ezitat prea mult și te-ai rătăcit.")

            print("Reiei provocarea de la început!")
            return False

        print("Ai trecut pârâul, dar în luminiș vezi două treceri:")
        print("1. Traversezi puntea suspendată peste râpă")
        print("2. Te cațări pe stânca umedă și abruptă")

        alegere3 = input("> ").strip()

        if alegere3 == "1":
            print("Puntea ține și ajungi la Podul Oglinzilor Sonore!")
            return provocarea_cristalelor()
        else:
            print("Nu reușești să urci stânca și nu ajungi la pod.")
            print("Reiei provocarea de la început!")
            return False

    else:
        print("Ai ezitat prea mult și te-ai rătăcit.")
        print("Reiei provocarea de la început!")
        return False


# baza
if __name__ == "__main__":
    nume_jucator = input("Cum te numești? ").strip()

    while True:
        succes = drumul_spre_podul_oglinzilor(nume_jucator)

        if succes:
            print("\nAi trecut de această etapă!")
            break

        print("\nMai încearcă o dată!\n")
