def provocare3(nume):
    print("--- 3. DRUMUL SPRE SEIFUL CODULUI SECRET (AL TREILEA SIGILIU) ---")
    print(f"{nume}, ești în aripa veche a cetății, aproape de camera unde se află seiful.")
    print("Cum alegi să avansezi spre camera seifului?")
    print("1. Mergi pe coridorul principal, dar te ascunzi în nișe când trec patrulele")
    print("2. Cobori pe scara de serviciu spre subsolul arhivelor")
    alegere1 = input("> ").strip()

    if alegere1 == "1":
        print("Treci discret de patrule și ajungi direct în fața camerei cu seiful!")
    elif alegere1 == "2":
        print("În subsolul arhivelor vezi două treceri:")
        print("1. Ușa de fier din spatele rafturilor, care duce spre scara interioară")
        print("2. Coridorul lung din stânga, luminat slab de felinare")
        alegere2 = input("> ").strip()

        if alegere2 == "1":
            print("Ai ajuns pe scara interioară, chiar lângă camera seifului, dar ușa are două variante:")
            print("1. Verifici mai întâi dacă e încuiată și folosești cheia găsită în arhive")
            print("2. Împingi brusc ușa grea, fără să te uiți ce e în spate")
            alegere3 = input("> ").strip()

            if alegere3 == "1":
                print("Ușa se deschide silențios și intri în camera seifului!")
            else:
                print("Ușa scârțâie puternic și atrage paznicii! Ești capturat și reiei provocarea de la început.")
                return False
        else:
            print("Coridorul te duce înapoi spre curtea exterioară, departe de seif. Reiei etapa!")
            return False
    else:
        print("Ai rămas pe loc prea mult și ai fost reperat. Reiei provocarea de la început!")
        return False

    # --- PASUL 3 & 4: PROVOCAREA SEIFULUI CODULUI SECRET ---
    cod_secret = 63
    incercari = 4

    print("\nEști la seif! Pe lacăt scrie:")
    print("Indiciu: Prima cifră este DUBLUL celei de-a doua, a doua cifră este un număr IMPAR mai mare decât 2, iar suma celor doua numere este 9.")
    print("Ai 4 încercări să ghicești numărul din 2 cifre!")

    while incercari > 0:
        raspuns = input(f"Încercări rămase ({incercari}) -> Codul: ").strip()

        if not raspuns.isdigit():
            print("-> Introdu doar cifre (ex: 21)!")
            continue

        numar = int(raspuns)

        if numar == cod_secret:
            print("Clic! Seiful se deschide și iei AL TREILEA SIGILIU!")
            return True
        elif numar < cod_secret:
            print("-> Prea mic! Încearcă un număr MAI MARE.")
        else:
            print("-> Prea mare! Încearcă un număr MAI MIC.")

        incercari -= 1

    print("Ai epuizat încercările! Codul era 63. Capcana te-a prins și reiei etapa!")
    return False
# if __name__ == "__main__":
#     provocare3("Robert")
