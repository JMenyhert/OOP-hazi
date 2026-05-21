from auto import Auto


class Teherauto(Auto):

    def __init__(self, rendszam, tipus, berleti_dij, teherbiras):
        super().__init__(rendszam, tipus, berleti_dij)
        self.__teherbiras = teherbiras

    @property
    def teherbiras(self):
        return self.__teherbiras

    def auto_adatok(self):
        return f"Teherautó | Rendszám: {self.rendszam}, Típus: {self.tipus}, Díj: {self.berleti_dij} Ft/nap, Teherbírás: {self.__teherbiras} kg"