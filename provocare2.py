   
def provocare_2(nume):

    print("--- 2. DRUMUL SPRE TEMNITA GARDIANULUI (AL DOILEA SIGILIU) ---")
    print(f"{nume}, ai primul sigiliu si te apropii de temnita unde e pazit Al Doilea Sigiliu...")
    print("Cum intri in zona temnitei?\n 1. Cobori pe scarile de piatra cu o torta aprinsa... ")
    print("2. Intri prin tunelul de ventilație de lângă zid")
     
    alegere_1 = input("> ").strip()
    ajuns_la_temnita = False
    if alegere_1 == 1:
        print("\nScările te duc drept spre ușa temniței gardianului!")
        ajuns_la_temnita = True


       
