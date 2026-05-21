class Berles:

    def __init__(self, auto, datum, berlo_neve):
        self.__auto = auto
        self.__datum = datum
        self.__berlo_neve = berlo_neve

    @property
    def auto(self):
        return self.__auto

    @property
    def datum(self):
        return self.__datum

    @property
    def berlo_neve(self):
        return self.__berlo_neve

    def berles_adatok(self):
        return f"Bérlő: {self.__berlo_neve}, Dátum: {self.__datum}, Autó: {self.__auto.rendszam} - {self.__auto.tipus}, Díj: {self.__auto.berleti_dij} Ft"