from adatok import kezdo_adatok_betoltese


def menu_megjelenitese():
    print("\n AUTÓKÖLCSÖNZŐ RENDSZER ")
    print("1. Autók listázása")
    print("2. Autó bérlése")
    print("3. Bérlés lemondása")
    print("4. Bérlések listázása")
    print("0. Kilépés")


def main():
    kolcsonzo = kezdo_adatok_betoltese()

    print(f"Üdvözlünk a {kolcsonzo.nev} programjában!")

    while True:
        menu_megjelenitese()
        valasztas = input("Válassz egy menüpontot: ")

        if valasztas == "1":
            kolcsonzo.autok_listazasa()

        elif valasztas == "2":
            print("\nBérléshez választható autók:")
            kolcsonzo.autok_listazasa()

            rendszam = input("\nAdd meg a bérelni kívánt autó rendszámát: ")

            auto = kolcsonzo.auto_keresese_rendszam_alapjan(rendszam)

            if auto is None:
                print("Nincs ilyen rendszámú autó, kérlek a fent látott autók közül válassz.")
                continue

            # Foglalt dátumok kiírása
            foglalt_datumok = kolcsonzo.foglalt_datumok_listazasa(rendszam)

            if foglalt_datumok:
                print("\nFoglalt dátumok ehhez az autóhoz:")

            for datum in foglalt_datumok:
                print(f"- {datum}")

            else:
                print("\nEhhez az autóhoz jelenleg nincs foglalás.")

            datum = input("\nAdd meg a bérlés dátumát [ÉÉÉÉ-HH-NN]: ")
            berlo_neve = input("Add meg a bérlő nevét: ")

            ar = kolcsonzo.auto_berlese(rendszam, datum, berlo_neve)

            if ar is not None:
                print(f"\nSikeres bérlés, fizetni készpénzben és online is tud. Fizetendő összeg: {ar} Ft. Köszönjük, hogy minket választott!")

        elif valasztas == "3":
            print("\nAktuális bérlések:")
            kolcsonzo.berlesek_listazasa()

            print("\nAutók listája:")
            kolcsonzo.autok_listazasa()

            rendszam = input("\nAdd meg a lemondani kívánt autó rendszámát: ")
            datum = input("Add meg a bérlés dátumát [ÉÉÉÉ-HH-NN]: ")
            berlo_neve = input("Add meg a bérlő nevét: ")

            kolcsonzo.berles_lemondasa(rendszam, datum, berlo_neve)

        elif valasztas == "4":
            kolcsonzo.berlesek_listazasa()

        elif valasztas == "0":
            print("Kilépés a programból.")
            break

        else:
            print("Érvénytelen menüpont. Kérlek, próbáld újra.")


if __name__ == "__main__":
    main()