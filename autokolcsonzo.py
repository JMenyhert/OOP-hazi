from datetime import datetime
from berles import Berles


class Autokolcsonzo:

    def __init__(self, nev):
        self.__nev = nev
        self.__autok = []
        self.__berlesek = []

    @property
    def nev(self):
        return self.__nev

    @property
    def autok(self):
        return self.__autok

    @property
    def berlesek(self):
        return self.__berlesek

    def auto_hozzaadasa(self, auto):
        self.__autok.append(auto)

    def berles_hozzaadasa(self, berles):
        self.__berlesek.append(berles)

    def autok_listazasa(self):
        if not self.__autok:
            print("Nincs autó a rendszerben.")
            return

        print("\nElérhető autók:")
        for auto in self.__autok:
            print(auto.auto_adatok())

    def datum_ervenyes(self, datum):
        try:
            megadott_datum = datetime.strptime(datum, "%Y-%m-%d").date()
            mai_datum = datetime.now().date()

            if megadott_datum < mai_datum:
                return False

            return True

        except ValueError:
            return False

    def auto_keresese_rendszam_alapjan(self, rendszam):
        for auto in self.__autok:
            if auto.rendszam.lower() == rendszam.lower():
                return auto
        return None

    def auto_szabad_e(self, rendszam, datum):
        for berles in self.__berlesek:
            if berles.auto.rendszam.lower() == rendszam.lower() and berles.datum == datum:
                return False
        return True

    def auto_berlese(self, rendszam, datum, berlo_neve):
        try:
            if not self.datum_ervenyes(datum):
                raise ValueError("Érvénytelen dátum. Helyes forma a dátumhoz: ÉÉÉÉ-HH-NN, és nem lehet múltbeli dátum.")

            auto = self.auto_keresese_rendszam_alapjan(rendszam)

            if auto is None:
                raise ValueError("Nincs ilyen rendszámú autó.")

            if not self.auto_szabad_e(rendszam, datum):
                raise ValueError("Ez az autó ezen a napon már foglalt.")

            uj_berles = Berles(auto, datum, berlo_neve)
            self.__berlesek.append(uj_berles)

            return auto.berleti_dij

        except ValueError as hiba:
            print(f"Hiba: {hiba}")
            return None

    def berles_lemondasa(self, rendszam, datum, berlo_neve):
        for berles in self.__berlesek:
            if (
                berles.auto.rendszam.lower() == rendszam.lower()
                and berles.datum == datum
                and berles.berlo_neve.lower() == berlo_neve.lower()
            ):
                self.__berlesek.remove(berles)
                print("A bérlés sikeresen lemondva.")
                return

        print("Nem található ilyen bérlés.")

    def berlesek_listazasa(self):
        if not self.__berlesek:
            print("Jelenleg nincs aktív bérlés.")
            return

        print("\nAktuális bérlések:")
        for berles in self.__berlesek:
            print(berles.berles_adatok())

    def foglalt_datumok_listazasa(self, rendszam):
    # Kilistázza az adott autó azon dátumait, amikor foglalt

        foglalt_datumok = []

        for berles in self.__berlesek:
            if berles.auto.rendszam.lower() == rendszam.lower():
                foglalt_datumok.append(berles.datum)

        return foglalt_datumok