from szemelyauto import Szemelyauto
from teherauto import Teherauto
from berles import Berles
from autokolcsonzo import Autokolcsonzo


def kezdo_adatok_betoltese():
    
    kolcsonzo = Autokolcsonzo("M Autókölcsönző")

    # Kezdő autók létrehozása.
    auto1 = Szemelyauto("QWA-845", "Ford Fiesta", 13000, 4)
    auto2 = Szemelyauto("LKJ-496", "Skoda Octavia", 15000, 5)
    auto3 = Teherauto("GHI-789", "Ford Transit", 27000, 1200)

    # Hozzáadjuk az autókat a kölcsönzőhöz
    kolcsonzo.auto_hozzaadasa(auto1)
    kolcsonzo.auto_hozzaadasa(auto2)
    kolcsonzo.auto_hozzaadasa(auto3)

    # Kezdő bérlések létrehozása
    kolcsonzo.berles_hozzaadasa(Berles(auto1, "2026-05-20", "Kovács János"))
    kolcsonzo.berles_hozzaadasa(Berles(auto2, "2026-05-21", "Kiss Anna"))
    kolcsonzo.berles_hozzaadasa(Berles(auto3, "2026-06-01", "Juhász Béla"))
    kolcsonzo.berles_hozzaadasa(Berles(auto1, "2026-06-02", "Szabó Ilona"))

    return kolcsonzo