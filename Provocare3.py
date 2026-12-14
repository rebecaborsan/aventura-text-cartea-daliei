def provocare3(nume):
    print("--- DRUMUL SPRE SEIFUL CODULUI SECRET (AL TREILEA SIGILIU) ---")
    print(f"{nume}, ești în aripa veche a cetății, aproape de camera unde se află seiful.")
    print("Cum alegi să avansezi spre camera seifului?")
    print("1. Mergi pe coridorul principal, dar te ascunzi în nișe când trec patrulele")
    print("2. Cobori pe scara de serviciu spre subsolul arhivelor")
    alegere1 = input("> ").strip()

    if alegere1 == "1":
        print("Treci discret de patrule și ajungi direct în fața camerei cu seiful!")
        return True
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
                return True
            else:
                print("Ușa scârțâie puternic și atrage paznicii! Ești capturat și reiei provocarea de la început.")
                return False
        else:
            print("Coridorul te duce înapoi spre curtea exterioară, departe de seif. Reiei etapa!")
            return False
    else:
        print("Ai rămas pe loc prea mult și ai fost reperat. Reiei provocarea de la început!")
        return False