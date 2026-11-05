"""Obliczenia i obsługa plików Analizatora budżetu."""

import csv
import re
from datetime import date
from decimal import Decimal
from pathlib import Path


POLA_CSV = ["data", "typ", "kategoria", "kwota", "opis"]


def utworz_transakcje(data, typ, kategoria, kwota, opis=""):
    """Sprawdź dane i zwróć jedną transakcję jako słownik."""
    data = data.strip()
    try:
        poprawna_data = date.fromisoformat(data)
    except ValueError:
        raise ValueError("Podaj prawdziwą datę w formacie RRRR-MM-DD.") from None
    if poprawna_data.isoformat() != data:
        raise ValueError("Data musi mieć format RRRR-MM-DD, np. 2026-10-05.")

    typ = typ.strip().lower()
    if typ not in ("przychod", "wydatek"):
        raise ValueError("Typ to 'przychod' albo 'wydatek' (bez polskich znaków).")

    kategoria = kategoria.strip()
    if not kategoria:
        raise ValueError("Kategoria nie może być pusta.")

    tekst_kwoty = kwota.strip()
    if not re.fullmatch(r"[0-9]{1,9}([.,][0-9]{1,2})?", tekst_kwoty):
        raise ValueError("Kwota może mieć do 9 cyfr przed i do 2 cyfr po przecinku.")
    kwota = Decimal(tekst_kwoty.replace(",", "."))
    if kwota <= 0:
        raise ValueError("Kwota musi być większa od zera.")

    return {
        "data": data,
        "typ": typ,
        "kategoria": kategoria,
        "kwota": kwota,
        "opis": opis.strip(),
    }


def sprawdz_miesiac(miesiac):
    """Pusty tekst oznacza wszystkie miesiące; pozostałe mają format RRRR-MM."""
    miesiac = miesiac.strip()
    if not miesiac:
        return ""
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}", miesiac):
        raise ValueError("Miesiąc musi mieć format RRRR-MM, np. 2026-10.")
    try:
        date.fromisoformat(miesiac + "-01")
    except ValueError:
        raise ValueError("Podaj istniejący miesiąc, np. 2026-10.") from None
    return miesiac


def wczytaj_csv(sciezka):
    """Wczytaj cały plik. Błędny wiersz przerywa odczyt bez zwracania części danych."""
    transakcje = []
    # utf-8-sig obsługuje też pliki UTF-8 z nagłówkiem BOM, np. z Windowsa.
    with Path(sciezka).open("r", encoding="utf-8-sig", newline="") as plik:
        czytnik = csv.DictReader(plik, strict=True)
        try:
            if czytnik.fieldnames != POLA_CSV:
                raise ValueError("Nagłówek CSV musi być: " + ",".join(POLA_CSV))
            for wiersz in czytnik:
                if None in wiersz or any(wartosc is None for wartosc in wiersz.values()):
                    raise ValueError(f"Wiersz {czytnik.line_num}: niewłaściwa liczba kolumn.")
                try:
                    transakcja = utworz_transakcje(
                        wiersz["data"], wiersz["typ"], wiersz["kategoria"],
                        wiersz["kwota"], wiersz["opis"],
                    )
                except ValueError as blad:
                    raise ValueError(f"Wiersz {czytnik.line_num}: {blad}") from None
                transakcje.append(transakcja)
        except csv.Error as blad:
            raise ValueError(f"Niepoprawny CSV w okolicy wiersza {czytnik.line_num}: {blad}") from None
    return transakcje


def zapisz_csv(transakcje, sciezka):
    """Zapisz transakcje w UTF-8; kwoty w pliku mają kropkę dziesiętną."""
    sciezka = Path(sciezka)
    sciezka.parent.mkdir(parents=True, exist_ok=True)
    with sciezka.open("w", encoding="utf-8", newline="") as plik:
        pisarz = csv.DictWriter(plik, fieldnames=POLA_CSV)
        pisarz.writeheader()
        for transakcja in transakcje:
            wiersz = transakcja.copy()
            wiersz["kwota"] = f"{transakcja['kwota']:.2f}"
            pisarz.writerow(wiersz)


def filtruj_transakcje(transakcje, typ="", kategoria="", miesiac=""):
    """Zastosuj wszystkie niepuste filtry jednocześnie."""
    typ = typ.strip().lower()
    if typ not in ("", "przychod", "wydatek"):
        raise ValueError("Filtr typu to 'przychod', 'wydatek' albo pusty tekst.")
    kategoria = kategoria.strip().casefold()
    miesiac = sprawdz_miesiac(miesiac)
    wynik = []
    for transakcja in transakcje:
        if typ and transakcja["typ"] != typ:
            continue
        if kategoria and transakcja["kategoria"].casefold() != kategoria:
            continue
        if miesiac and not transakcja["data"].startswith(miesiac):
            continue
        wynik.append(transakcja)
    return wynik


def sortuj_transakcje(transakcje, wedlug="data", malejaco=False):
    """Zwróć nową listę; kolejność danych źródłowych pozostaje bez zmian."""
    if wedlug not in ("data", "kwota"):
        raise ValueError("Można sortować według 'data' albo 'kwota'.")
    return sorted(transakcje, key=lambda transakcja: transakcja[wedlug], reverse=malejaco)


def podsumuj(transakcje):
    """Policz przychody, wydatki, saldo i wydatki dla każdej kategorii."""
    przychody = Decimal("0.00")
    wydatki = Decimal("0.00")
    wydatki_kategorie = {}
    for transakcja in transakcje:
        kwota = transakcja["kwota"]
        if transakcja["typ"] == "przychod":
            przychody += kwota
        else:
            wydatki += kwota
            kategoria = transakcja["kategoria"]
            if kategoria not in wydatki_kategorie:
                wydatki_kategorie[kategoria] = Decimal("0.00")
            wydatki_kategorie[kategoria] += kwota
    return {
        "przychody": przychody,
        "wydatki": wydatki,
        "saldo": przychody - wydatki,
        "wydatki_kategorie": wydatki_kategorie,
    }
