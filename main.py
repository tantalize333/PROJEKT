"""Menu konsolowe Analizatora budżetu. Uruchom: python3 main.py lub py -3 main.py."""

from pathlib import Path

from finanse import (
    filtruj_transakcje,
    podsumuj,
    sortuj_transakcje,
    utworz_transakcje,
    wczytaj_csv,
    zapisz_csv,
)


# Ścieżki liczymy względem pliku programu, a nie bieżącego katalogu terminala.
KATALOG_PROJEKTU = Path(__file__).resolve().parent
PLIK_PRZYKLADOWY = KATALOG_PROJEKTU / "dane" / "przyklad.csv"
PLIK_UZYTKOWNIKA = KATALOG_PROJEKTU / "dane" / "moje_transakcje.csv"


def formatuj_kwote(kwota):
    return f"{kwota:.2f}".replace(".", ",") + " zł"


def pokaz_transakcje(transakcje):
    if not transakcje:
        print("Brak transakcji spełniających warunki.")
        return
    print(f"\n{'Data':10} | {'Typ':8} | {'Kategoria':18} | {'Kwota':>14} | Opis")
    print("-" * 85)
    for transakcja in transakcje:
        print(
            f"{transakcja['data']:10} | {transakcja['typ']:8} | "
            f"{transakcja['kategoria']:18} | {formatuj_kwote(transakcja['kwota']):>14} | "
            f"{transakcja['opis']}"
        )
    print(f"Liczba transakcji: {len(transakcje)}")


def pobierz_transakcje():
    print("\nDODAWANIE TRANSAKCJI")
    data = input("Data (RRRR-MM-DD): ")
    typ = input("Typ (przychod / wydatek): ")
    kategoria = input("Kategoria (np. Jedzenie, Transport, Stypendium): ")
    kwota = input("Kwota w zł, np. 12,50: ")
    opis = input("Opis (opcjonalny): ")
    return utworz_transakcje(data, typ, kategoria, kwota, opis)


def pokaz_filtrowanie(transakcje):
    print("\nFILTRY — Enter pomija dany filtr. Kilka filtrów działa jednocześnie.")
    typ = input("Typ (przychod / wydatek): ")
    kategoria = input("Dokładna nazwa kategorii (wielkość liter jest dowolna): ")
    miesiac = input("Miesiąc (RRRR-MM): ")
    wynik = filtruj_transakcje(transakcje, typ, kategoria, miesiac)
    print("Sortowanie: 1 — data rosnąco, 2 — data malejąco,")
    print("            3 — kwota rosnąco, 4 — kwota malejąco.")
    wybor = input("Wybierz [1]: ").strip() or "1"
    if wybor not in ("1", "2", "3", "4"):
        raise ValueError("Wybierz sposób sortowania od 1 do 4.")
    wedlug = "data" if wybor in ("1", "2") else "kwota"
    pokaz_transakcje(sortuj_transakcje(wynik, wedlug, wybor in ("2", "4")))


def pokaz_podsumowanie(transakcje):
    miesiac = input("Miesiąc (RRRR-MM) lub Enter, aby analizować wszystkie dane: ")
    wybrane = filtruj_transakcje(transakcje, miesiac=miesiac)
    if not wybrane:
        print("Brak transakcji w wybranym okresie.")
        return
    wynik = podsumuj(wybrane)
    print(f"\nPODSUMOWANIE — {miesiac.strip() or 'wszystkie dane'}")
    print(f"Liczba transakcji: {len(wybrane)}")
    print(f"Przychody: {formatuj_kwote(wynik['przychody'])}")
    print(f"Wydatki:   {formatuj_kwote(wynik['wydatki'])}")
    print(f"Saldo:     {formatuj_kwote(wynik['saldo'])}")
    print("Saldo to przychody minus wydatki w wybranych danych.")
    print("\nWydatki według kategorii:")
    kategorie = wynik["wydatki_kategorie"]
    if not kategorie:
        print("Brak wydatków.")
    for kategoria in sorted(kategorie):
        print(f"  {kategoria}: {formatuj_kwote(kategorie[kategoria])}")


def zapisz_dane(transakcje):
    zapisz_csv(transakcje, PLIK_UZYTKOWNIKA)
    print(f"Zapisano {len(transakcje)} transakcji do: {PLIK_UZYTKOWNIKA}")


def main():
    print("ANALIZATOR BUDŻETU — przychody i wydatki w PLN")
    plik_startowy = PLIK_UZYTKOWNIKA if PLIK_UZYTKOWNIKA.exists() else PLIK_PRZYKLADOWY
    transakcje = []
    try:
        transakcje = wczytaj_csv(plik_startowy)
        print(f"Wczytano {len(transakcje)} transakcji z: {plik_startowy}")
        if plik_startowy == PLIK_PRZYKLADOWY:
            print("To fikcyjne dane do demonstracji. Własny zapis nie zmieni przykładu.")
    except (OSError, ValueError) as blad:
        print(f"Nie udało się wczytać danych: {blad}")
        print("Lista jest pusta. Możesz dodać transakcje lub wczytać inny plik.")

    niezapisane_zmiany = False
    while True:
        print("\n1. Pokaż wszystkie transakcje")
        print("2. Dodaj transakcję")
        print("3. Filtruj i sortuj transakcje")
        print("4. Podsumowanie finansów")
        print("5. Wczytaj plik CSV (zastępuje bieżącą listę)")
        print("6. Zapisz dane do moje_transakcje.csv")
        print("0. Zakończ")
        wybor = input("Wybierz opcję: ").strip()
        try:
            if wybor == "1":
                pokaz_transakcje(sortuj_transakcje(transakcje))
            elif wybor == "2":
                nowa_transakcja = pobierz_transakcje()
                transakcje.append(nowa_transakcja)
                niezapisane_zmiany = True
                print("Dodano transakcję. Użyj opcji 6, aby ją zapisać.")
            elif wybor == "3":
                pokaz_filtrowanie(transakcje)
            elif wybor == "4":
                pokaz_podsumowanie(transakcje)
            elif wybor == "5":
                if niezapisane_zmiany:
                    zgoda = input("Utracisz niezapisane zmiany. Wczytać inny plik? [t/N]: ")
                    if zgoda.strip().lower() != "t":
                        continue
                tekst_sciezki = input("Ścieżka CSV lub Enter, aby wczytać przykład: ").strip()
                sciezka = Path(tekst_sciezki).expanduser() if tekst_sciezki else PLIK_PRZYKLADOWY
                # Podmiana następuje dopiero po udanym odczycie całego pliku.
                nowe_transakcje = wczytaj_csv(sciezka)
                transakcje = nowe_transakcje
                niezapisane_zmiany = True
                print(f"Wczytano {len(transakcje)} transakcji. Opcja 6 zapisze tę listę jako własne dane.")
            elif wybor == "6":
                zapisz_dane(transakcje)
                niezapisane_zmiany = False
            elif wybor == "0":
                if niezapisane_zmiany:
                    decyzja = input("Zapisać zmiany przed wyjściem? [t — tak / n — nie / Enter — wróć]: ")
                    if decyzja.strip().lower() == "t":
                        zapisz_dane(transakcje)
                    elif decyzja.strip().lower() != "n":
                        continue
                print("Do zobaczenia!")
                break
            else:
                print("Nie ma takiej opcji. Wybierz liczbę z menu.")
        except (OSError, ValueError) as blad:
            print(f"Błąd: {blad}")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nPrzerwano program. Niezapisane zmiany nie zostały zapisane.")
