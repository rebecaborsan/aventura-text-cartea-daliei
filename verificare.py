import logging
import tkinter as tk
from math import sin, tau
from queue import Empty, Queue
from threading import Thread
from tkinter import ttk
from types import FunctionType

import main
import provocare1
import provocare2
import Provocare3


FUNDAL = "#142522"
PANOU = "#203731"
CREM = "#f4ead3"
AURIU = "#edbd65"
CERNEALA = "#252d27"

HARTA_LATIME = 940
HARTA_INALTIME = 230
LOCURI = (
    (90, 139, "Poiana"),
    (275, 119, "Podul Oglinzilor"),
    (467, 151, "Temnița Gardianului"),
    (654, 115, "Seiful Secret"),
    (850, 143, "Poarta Comorii"),
)


def functii_pentru_fereastra(modul, citeste, afiseaza):
    # Folosim input si print din fereastra pentru functiile jocului.
    context = vars(modul).copy()
    context.update(input=citeste, print=afiseaza)
    for nume, valoare in vars(modul).items():
        if isinstance(valoare, FunctionType) and valoare.__globals__ is vars(modul):
            functie = FunctionType(
                valoare.__code__, context, valoare.__name__,
                valoare.__defaults__, valoare.__closure__,
            )
            functie.__kwdefaults__ = valoare.__kwdefaults__
            context[nume] = functie
    return context


def ruleaza_jocul(citeste, afiseaza, intra_in_loc):
    joc = functii_pentru_fereastra(main, citeste, afiseaza)

    def cu_deplasare(functie, loc):
        def incepe_provocarea(nume):
            intra_in_loc(loc)
            return functie(nume)

        return incepe_provocarea

    provocari = (
        (provocare1, "drumul_spre_podul_oglinzilor"),
        (provocare2, "provocare_2"),
        (Provocare3, "provocare3"),
    )
    for loc, (modul, nume) in enumerate(provocari, start=1):
        functii = functii_pentru_fereastra(modul, citeste, afiseaza)
        joc[nume] = cu_deplasare(functii[nume], loc)

    final_original = joc["final_joc"]

    def final_cu_deplasare(nume, sigilii):
        if len(sigilii) == 3:
            intra_in_loc(4)
        final_original(nume, sigilii)

    joc["final_joc"] = final_cu_deplasare
    joc["joaca"]()


class JocCuHarta:
    def __init__(self, root):
        self.root = root
        self.root.title("Cele trei sigilii")
        self.root.geometry("940x660")
        self.root.minsize(680, 540)
        self.root.configure(bg=FUNDAL)
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(2, weight=1)

        self.evenimente = Queue()
        self.raspunsuri = Queue()
        self.loc = 0
        self.pozitie = LOCURI[0][:2]
        self.sigilii = 0
        self.in_mers = False
        self.asteapta_raspuns = False

        antet = tk.Frame(root, bg=FUNDAL)
        antet.grid(row=0, column=0, sticky="ew", padx=25, pady=(18, 12))
        tk.Label(
            antet, text="Cele trei sigilii", font=("Georgia", 28, "bold"),
            bg=FUNDAL, fg=CREM,
        ).pack(side="left")
        self.progres = tk.Label(
            antet, font=("Helvetica", 13, "bold"), bg=FUNDAL, fg=AURIU,
        )
        self.progres.pack(side="right")

        self.harta = tk.Canvas(
            root, height=236, bg="#dfd5ad", highlightthickness=0, borderwidth=0,
        )
        self.harta.grid(row=1, column=0, sticky="ew", padx=25)
        self.harta.bind("<Configure>", self.deseneaza_harta)

        jurnal = tk.Frame(root, bg=PANOU)
        jurnal.grid(row=2, column=0, sticky="nsew", padx=25, pady=(12, 0))

        self.locatie = tk.Label(
            jurnal, anchor="w", font=("Georgia", 18, "bold"), bg=PANOU, fg=CREM,
        )
        self.locatie.pack(fill="x", padx=15, pady=(10, 4))
        corp = tk.Frame(jurnal, bg="#f6edda")
        corp.pack(fill="both", expand=True, padx=12, pady=(0, 12))
        self.text = tk.Text(
            corp, wrap="word", state="disabled", font=("Helvetica", 13), height=8,
            bg="#f6edda", fg=CERNEALA, relief="flat", borderwidth=0,
            padx=14, pady=10, spacing3=3,
        )
        scroll = ttk.Scrollbar(corp, command=self.text.yview)
        scroll.pack(side="right", fill="y")
        self.text.configure(yscrollcommand=scroll.set)
        self.text.pack(side="left", fill="both", expand=True)
        self.text.tag_configure("raspuns", foreground="#536f5d", spacing1=5, spacing3=8)

        comenzi = tk.Frame(root, bg=FUNDAL)
        comenzi.grid(row=3, column=0, sticky="ew", padx=25, pady=(9, 17))
        self.prompt = tk.Label(
            comenzi, anchor="w", justify="left", font=("Helvetica", 12, "bold"),
            bg=FUNDAL, fg=CREM, wraplength=630,
        )
        self.prompt.pack(fill="x", pady=(0, 5))
        self.prompt.bind("<Configure>", self.potriveste_promptul)
        self.intrare = ttk.Entry(comenzi, font=("Helvetica", 13))
        self.intrare.pack(side="left", fill="x", expand=True, ipady=4)
        self.intrare.bind("<Return>", self.trimite)
        self.trimite_buton = ttk.Button(comenzi, text="Trimite", command=self.trimite)
        self.trimite_buton.pack(side="left", padx=(9, 0))
        self.reporneste = ttk.Button(comenzi, text="Joacă din nou", command=self.porneste)
        self.reporneste.pack(side="right", padx=(6, 0))

        self.porneste()
        self.root.after(16, self.proceseaza_evenimente)

    def potriveste_promptul(self, event):
        self.prompt.configure(wraplength=max(1, event.width - 8))

    def porneste(self):
        self.loc = 0
        self.pozitie = LOCURI[0][:2]
        self.sigilii = 0
        self.text.configure(state="normal")
        self.text.delete("1.0", "end")
        self.text.configure(state="disabled")
        self.actualizeaza_progresul()
        self.deseneaza_harta()
        self.stare_intrare(False, "Aventura începe…")
        self.reporneste.state(["disabled"])
        Thread(target=self.ruleaza, daemon=True).start()

    def actualizeaza_progresul(self):
        self.locatie.configure(text=LOCURI[self.loc][2])
        self.progres.configure(text=f"Sigilii  {self.sigilii} / 3")

    def deseneaza_harta(self, _event=None):
        harta = self.harta
        latime = harta.winfo_width()
        inaltime = harta.winfo_height()
        if latime <= 1 or inaltime <= 1:
            return

        self.scara_x = latime / HARTA_LATIME
        self.scara_y = inaltime / HARTA_INALTIME
        harta.delete("all")

        # Marim sau micsoram harta dupa fereastra.
        def puncte(coordonate):
            return [
                valoare * (self.scara_x if index % 2 == 0 else self.scara_y)
                for index, valoare in enumerate(coordonate)
            ]

        def forma(metoda, *coordonate, **stil):
            metoda(*puncte(coordonate), **stil)

        forma(harta.create_polygon, 0, 75, 120, 20, 294, 65, 448, 18, 614, 62,
              768, 14, 940, 55, 940, 230, 0, 230, fill="#b8bc8d", outline="")
        forma(harta.create_polygon, 0, 131, 130, 77, 318, 100, 453, 69, 590, 86,
              755, 73, 940, 99, 940, 230, 0, 230, fill="#809668", outline="")
        forma(harta.create_polygon, 0, 179, 150, 152, 300, 180, 453, 160, 600, 185,
              760, 162, 940, 172, 940, 230, 0, 230, fill="#6a825d", outline="")
        forma(harta.create_line, 302, -15, 244, 68, 286, 129, 301, 188, 340, 247,
              fill="#48777b", width=28, smooth=True)
        forma(harta.create_line, 302, -15, 244, 68, 286, 129, 301, 188, 340, 247,
              fill="#85b5ae", width=17, smooth=True)

        for x, y, marime in (
            (36, 149, 16), (56, 117, 18), (136, 88, 14), (159, 93, 18),
            (185, 143, 13), (216, 103, 13), (317, 107, 17), (358, 111, 21),
            (395, 148, 14), (519, 105, 13), (541, 89, 15), (712, 106, 19),
            (735, 132, 15), (909, 143, 18),
        ):
            forma(harta.create_rectangle, x - 2, y - 4, x + 2, y + 5,
                  fill="#675843", outline="")
            forma(harta.create_polygon, x, y - marime, x - 9, y, x + 9, y,
                  fill="#344f46", outline="")

        for index, (inceput, sfarsit) in enumerate(zip(LOCURI, LOCURI[1:])):
            ruta = (*inceput[:2], *sfarsit[:2])
            forma(harta.create_line, *ruta, fill="#53654c", width=9, capstyle="round")
            culoare = AURIU if index < self.loc else "#e2d3ab"
            forma(harta.create_line, *ruta, fill=culoare, width=5, capstyle="round")

        # Desenam podul, temnita, seiful si poarta.
        for x in range(250, 301, 10):
            forma(harta.create_rectangle, x, 111, x + 9, 127,
                  fill="#b68e64", outline="#604c3e")
        for x, y, lat, inalt in ((467, 141, 48, 34), (654, 105, 36, 50), (850, 133, 74, 52)):
            forma(harta.create_rectangle, x - lat / 2, y - inalt, x + lat / 2, y,
                  fill="#aba28c", outline="#484a40", width=2)
            for pozitie in range(int(x - lat / 2), int(x + lat / 2), 14):
                forma(harta.create_rectangle, pozitie, y - inalt - 8,
                      min(pozitie + 9, x + lat / 2), y - inalt,
                      fill="#aba28c", outline="#484a40")
            forma(harta.create_arc, x - 9, y - 25, x + 9, y - 7,
                  start=0, extent=180, fill="#3c4239", outline="")
            forma(harta.create_rectangle, x - 9, y - 16, x + 9, y,
                  fill="#3c4239", outline="")

        for index, (x, y, nume) in enumerate(LOCURI):
            activ = index == self.loc
            obtinut = 0 < index <= self.sigilii
            culoare = AURIU if activ or obtinut else CREM
            forma(harta.create_oval, x - 8, y - 8, x + 8, y + 8,
                  fill=culoare, outline=FUNDAL, width=2)
            forma(harta.create_text, x, y + 42, text=nume, fill="#1e322a",
                  font=("Helvetica", 11, "bold" if activ else "normal"))
            if obtinut:
                forma(harta.create_text, x, y - 8, text="◆", fill="#6f5027",
                      font=("Helvetica", 12, "bold"))

        self.deseneaza_calatorul(*self.pozitie)

    def deseneaza_calatorul(self, x, y, pas=0):
        self.harta.delete("calator")
        x *= self.scara_x
        y = (y - 11 - abs(pas)) * self.scara_y
        sus = y - 24
        culoare = "#462b30"
        stil = {"tags": "calator"}
        self.harta.create_oval(x - 10, y + 2, x + 10, y + 8, fill="#34453b", outline="", **stil)
        self.harta.create_line(x, y - 10, x - 5 - pas, y + 2, fill=culoare, width=4, **stil)
        self.harta.create_line(x, y - 10, x + 5 + pas, y + 2, fill=culoare, width=4, **stil)
        self.harta.create_polygon(
            x - 5, sus + 4, x + 5, sus + 4, x + 10, y - 7, x - 10, y - 7,
            fill="#a24d39", outline=culoare, width=2, **stil,
        )
        self.harta.create_oval(x - 6, sus - 8, x + 6, sus + 4, fill="#f3cf96", outline=culoare, **stil)
        self.harta.create_line(x - 8, sus - 4, x + 8, sus - 4, fill=culoare, width=3, **stil)

    def muta_calatorul(self, loc):
        self.in_mers = True
        x1, y1 = self.pozitie
        x2, y2, _ = LOCURI[loc]

        def cadru(index):
            t = index / 28
            self.pozitie = (x1 + (x2 - x1) * t, y1 + (y2 - y1) * t)
            if self.harta.winfo_width() > 1:
                self.deseneaza_calatorul(*self.pozitie, pas=sin(t * tau * 4) * 3)
            if index < 28:
                self.root.after(20, cadru, index + 1)
            else:
                self.loc = loc
                self.in_mers = False
                self.actualizeaza_progresul()
                self.deseneaza_harta()

        cadru(0)

    def scrie(self, text, eticheta=None):
        self.text.configure(state="normal")
        self.text.insert("end", text, (eticheta,) if eticheta else ())
        self.text.see("end")
        self.text.configure(state="disabled")

    def stare_intrare(self, asteapta, prompt):
        self.asteapta_raspuns = asteapta
        self.prompt.configure(text=prompt)
        stare = ["!disabled"] if asteapta else ["disabled"]
        self.intrare.state(stare)
        self.trimite_buton.state(stare)
        if asteapta:
            self.intrare.focus_set()

    def trimite(self, _event=None):
        if self.asteapta_raspuns:
            raspuns = self.intrare.get()
            self.intrare.delete(0, "end")
            if raspuns:
                self.scrie(f"› {raspuns}\n", "raspuns")
            self.stare_intrare(False, "")
            self.raspunsuri.put(raspuns)

    def proceseaza_evenimente(self):
        while not self.in_mers:
            try:
                tip, continut = self.evenimente.get_nowait()
            except Empty:
                break
            if tip == "text":
                self.scrie(continut)
            elif tip == "input":
                self.stare_intrare(True, continut.strip() if continut.strip() not in ("", ">") else "Răspunsul tău")
            elif tip == "loc" and continut != self.loc:
                self.sigilii = continut - 1
                self.actualizeaza_progresul()
                self.muta_calatorul(continut)
            elif tip == "gata":
                self.stare_intrare(False, continut)
                self.reporneste.state(["!disabled"])
        self.root.after(16, self.proceseaza_evenimente)

    def ruleaza(self):
        # Jocul asteapta raspunsul, iar fereastra ramane activa.
        def citeste(prompt=""):
            self.evenimente.put(("input", prompt))
            return self.raspunsuri.get()

        def afiseaza(*valori, sep=" ", end="\n"):
            self.evenimente.put(("text", sep.join(map(str, valori)) + end))

        def intra_in_loc(loc):
            self.evenimente.put(("loc", loc))

        try:
            ruleaza_jocul(citeste, afiseaza, intra_in_loc)
        except Exception:
            logging.exception("Jocul s-a oprit")
            self.evenimente.put(("gata", "Jocul s-a oprit. Poți porni o rundă nouă."))
        else:
            self.evenimente.put(("gata", "Ai găsit comoara!"))


if __name__ == "__main__":
    fereastra = tk.Tk()
    JocCuHarta(fereastra)
    fereastra.mainloop()
