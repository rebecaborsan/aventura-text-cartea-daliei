def provocare_2(nume):

    print("--- 2. DRUMUL SPRE TEMNITA GARDIANULUI (AL DOILEA SIGILIU) ---")
    print(f"{nume}, ai primul sigiliu si te apropii de temnita unde e pazit Al Doilea Sigiliu...")
    print("Cum intri in zona temnitei?\n 1. Cobori pe scarile de piatra cu o torta aprinsa... ")
    print("2. Intri prin tunelul de ventilație de lângă zid")     
    alegere_1 = input("> ").strip()
    ajuns_la_temnita = False
    if alegere_1 == "1":
        print("\nScările te duc drept spre ușa temniței gardianului!")
        ajuns_la_temnita = True
    elif alegere_1 == "2":
        print("\nTe strecori prin tunelul îngust și ieși chiar în spatele temniței, fără să faci zgomot.")
        ajuns_la_temnita = True
    else:
        print("\nOpțiune invalidă! Rămâi pe loc în întuneric.")

    if ajuns_la_temnita:
        print(f"\n{nume}, stai în fața ușii temniței. Ce faci în continuare?")
        print("1. Încerci să descui ușa cu o cheie găsită pe perete")
        print("2. Privești prin vizor pentru a vedea cine este înăuntru")

        alegere_2 = input("> ").strip()
        if alegere_2 == "1":
            print("\nÎncuietoarea cedează cu un clic! Ai pătruns în temniță și ai trecut de provocare.")
            return True
        elif alegere_2 == "2":
            print("\nÎl observi pe gardian adormit și intri cu grijă fără să-l trezești. Provocare reușită!")
            return True
        else:
            print("\nAi făcut prea mult zgomot și ai fost nevoit să te retragi.")
            return False

    if not ajuns_la_temnita:
        return False
        
    print("Gardianul te privește rece: 'Răspunde corect la cel puțin 3 din 4 întrebări!'\n")

    scor = 0

    r1 = input("1) Ce are orașe, dar niciun om; drumuri, dar nicio mașină; și apă, dar niciun pește? ").strip().lower()
    if r1 == "harta":
        print("Corect!\n")
        scor += 1
    else:
        print("Greșit! Răspunsul corect era: harta.\n")


    print("2) Care obiect devine mai mic de fiecare dată când îl folosești? (scrie doar litera: a / b / c / d)")
    print("a) creionul, b) săpunul, c) buretele, d) radiera")
    r2 = input("Răspunsul tău: ").strip().lower()
    if r2 == "b":
        print("Corect!\n")
        scor += 1
    else:
        print("Greșit! Răspunsul corect era: b.\n")

    r3 = input("3) Cu cât scoți mai mult din ea, cu atât devine mai mare. Ce este? ").strip().lower()
    if r3 == "groapa":
        print("Corect!\n")
        scor += 1
    else:
        print("Greșit! Răspunsul corect era: groapa.\n")

    print("4) Ce vine o dată pe minut, de două ori pe moment, dar niciodată într-o sută de ani? (scrie doar litera: a / b / c / d)")
    print("a) litera a, b) litera m, c) litera o, d) litera t")
    r4 = input("Răspunsul tău: ").strip().lower()
    if r4 == "b":
        print("Corect!\n")
        scor += 1
    else:
        print("Greșit! Răspunsul corect era: b.\n")

    print(f"Ai răspuns corect la {scor} din 4 întrebări.")

    if scor >= 3:
        print("Ai trecut proba!")
        return True
    else:
        print("Nu ai trecut proba.")
        return False
    return False 


def main():
    nume = input("Introdu numele jucătorului: ").strip() or "Aventurierule"

    rezultat_1 = provocare_1(nume)
    if rezultat_1:
        rezultat_2 = provocare_2(nume)
        if rezultat_2:
            print(f"\nFelicitări, {nume}! Ai dus la bun sfârșit ambele provocări!")
        else:
            print(f"\nAventura s-a oprit în zona temniței, {nume}. Mai încearcă!")
    else:
        print(f"\nNu ai reușit să treci de prima provocare, {nume}. Mai încearcă!")

if __name__ == "__main__":
    provocare_2("Ayan")


