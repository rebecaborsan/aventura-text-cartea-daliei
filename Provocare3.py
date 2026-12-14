def provocare3(nume):
    print("---  DRUMUL SPRE SEIFUL CODULUI SECRET (AL TREILEA SIGILIU) ---")
    print(f"{nume}, ești în aripa veche a cetății, aproape de camera unde se află seiful.")
    print("Cum alegi să avansezi spre camera seifului?")
    print("1. Mergi pe coridorul principal, dar te ascunzi în nișe când trec patrulele")
    print("2. Cobori pe scara de serviciu spre subsolul arhivelor")
    alegere1 = input("> ").strip()

    if alegere1 == "1":
        print("Treci discret de patrule și ajungi direct în fața camerei cu seiful!")
        return True
    elif alegere1 == "2":
        print("Cobori pe scara de serviciu spre subsolul arhivelor...")
        return True
    else:
        print("Ai rămas pe loc prea mult și ai fost reperat. Reiei provocarea de la început!")
        return False