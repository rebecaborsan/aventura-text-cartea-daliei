from provocare1 import drumul_spre_podul_oglinzilor
from provocare2 import provocare_2
from Provocare3 import provocare3


def inceput_joc():
    print("-"*29)
    print("Bun venit la jocul 'Aventura'")
    print("-"*29)

    nume = input("Care este numele tau?: ").strip()
    print(F"Salut,{nume}\n")

    print("Aceasta echipa a fost formata de:")
    echipa=["Ayan", "David", "Robert"]
    for membru in echipa:
        print(f"-{membru}")
    print()
    print("-"*20)
    print("REGULAMENTUL JOCULUI:".center(20))
    print("-"*20)
    print() 
    print("Vei explora un loc misterios. La fiecare destinatie ai de facut o alegere.")
    print("Alegerea pe care o faci va afecta finalul jocului!")
    print("Trebuie sa obtii toate cele 3 sigilii in ordine. Daca gresesti, reiei etapa.\n")

    return nume

def final_joc(nume, sigilii):
    if len(sigilii) == 3:
        print("\n====================================")
        print(f"Bravo, {nume}! Ai adunat toate cele trei sigilii")
        print("\n====================================")
        print("\nAsezi cele trei sigilii in ordinea potrivita, auzi un zgomot greu si poarta cetatii se deschide larg!")
        print(f"AI CASTIGAT, {nume}! Aventura este completa!")
    else:
        print("\nNu ai resuti sa aduni toate cele trei sigilii. Comoara ramane ascunsa!")

def joaca():
    nume = inceput_joc()
    sigilii = []

    while not drumul_spre_podul_oglinzilor(nume):
        print("\nIncearca din nou provocarea 1")
    sigilii.append("Primul Sigiliu")

    while not provocare_2(nume):
        print("\nIncearca din nou provocarea 2")
    sigilii.append("Al Doilea Sigiliu")

    while not provocare3(nume):
        print("\nIncearca din nou provocarea 3")
    sigilii.append("Al Treilea Sigiliu")

    final_joc(nume, sigilii)

if __name__ == "__main__":
    joaca()



   