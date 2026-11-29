"""Licznik wydatków — prosty projekt do nauki podstaw Pythona."""


def zamien_na_grosze(tekst):
    """Przelicz np. '12,50' na 1250 groszy, używając liczb całkowitych."""
    czesci = tekst.strip().replace(",", ".").split(".")
    if len(czesci) > 2 or not czesci[0].isdecimal():
        raise ValueError("Wpisz dodatnią kwotę, np. 12,50.")

    zlote = int(czesci[0])
    grosze = 0
    if len(czesci) == 2:
        if not czesci[1].isdecimal() or len(czesci[1]) > 2:
            raise ValueError("Po przecinku podaj jedną albo dwie cyfry.")
        grosze = int(czesci[1])
        if len(czesci[1]) == 1:
            grosze = grosze * 10

    kwota = zlote * 100 + grosze
    if kwota <= 0:
        raise ValueError("Kwota musi być większa od zera.")
    return kwota


def formatuj_kwote(grosze):
    # // daje pełne złote, % resztę groszy, a :02d dopisuje zero, np. 05.
    return f"{grosze // 100},{grosze % 100:02d} zł"


def dodaj_wydatek(wydatki):
    nazwa = input("Nazwa wydatku: ").strip()
    if not nazwa:
        raise ValueError("Nazwa wydatku nie może być pusta.")
    kwota = zamien_na_grosze(input("Kwota w zł, np. 12,50: "))
    # Jeden słownik opisuje jeden wydatek. append dodaje go do listy.
    wydatek = {"nazwa": nazwa, "kwota_grosze": kwota}
    wydatki.append(wydatek)
    print("Dodano wydatek.")


def pokaz_wydatki(wydatki):
    if not wydatki:
        print("Lista wydatków jest pusta.")
        return
    print("\nTWOJE WYDATKI:")
    for wydatek in wydatki:
        print(f"{wydatek['nazwa']}: {formatuj_kwote(wydatek['kwota_grosze'])}")


def pokaz_podsumowanie(wydatki):
    if not wydatki:
        print("Najpierw dodaj przynajmniej jeden wydatek.")
        return

    suma = 0
    najwiekszy = wydatki[0]
    # Pętla dodaje kwoty i zapamiętuje największy znaleziony wydatek.
    for wydatek in wydatki:
        suma = suma + wydatek["kwota_grosze"]
        if wydatek["kwota_grosze"] > najwiekszy["kwota_grosze"]:
            najwiekszy = wydatek

    print(f"Liczba wydatków: {len(wydatki)}")
    print(f"Suma wydatków: {formatuj_kwote(suma)}")
    print(f"Największy wydatek: {najwiekszy['nazwa']} — {formatuj_kwote(najwiekszy['kwota_grosze'])}")


def main():
    wydatki = []
    print("LICZNIK WYDATKÓW")
    print("Dane są przechowywane tylko do zamknięcia programu.")
    # Menu powtarza się, dopóki użytkownik nie wybierze opcji 0.
    while True:
        print("\n1. Dodaj wydatek")
        print("2. Pokaż wydatki")
        print("3. Pokaż podsumowanie")
        print("0. Zakończ")
        wybor = input("Wybierz opcję: ").strip()
        try:
            if wybor == "1":
                dodaj_wydatek(wydatki)
            elif wybor == "2":
                pokaz_wydatki(wydatki)
            elif wybor == "3":
                pokaz_podsumowanie(wydatki)
            elif wybor == "0":
                print("Do zobaczenia! Dane z tej sesji nie zostaną zapisane.")
                break
            else:
                print("Wybierz 0, 1, 2 albo 3.")
        except ValueError as blad:
            print(f"Błąd: {blad}")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nZakończono program. Dane z tej sesji nie zostały zapisane.")
