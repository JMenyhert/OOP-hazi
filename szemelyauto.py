from auto import Auto


class Szemelyauto(Auto):

    def __init__(self, rendszam, tipus, berleti_dij, ulohelyek_szama):
        super().__init__(rendszam, tipus, berleti_dij)
        self.__ulohelyek_szama = ulohelyek_szama

    @property
    def ulohelyek_szama(self):
        return self.__ulohelyek_szama

    def auto_adatok(self):
        return f"Személyautó | Rendszám: {self.rendszam}, Típus: {self.tipus}, Díj: {self.berleti_dij} Ft/nap, Ülőhelyek: {self.__ulohelyek_szama}"