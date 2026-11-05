"""Testy logiki budżetu, bez klikania w menu programu."""

import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

from finanse import (
    filtruj_transakcje,
    podsumuj,
    sortuj_transakcje,
    sprawdz_miesiac,
    utworz_transakcje,
    wczytaj_csv,
    zapisz_csv,
)


class TestFinanse(unittest.TestCase):
    def setUp(self):
        self.transakcje = [
            utworz_transakcje("2026-10-01", "przychod", "Praca", "1500.00"),
            utworz_transakcje("2026-10-02", "wydatek", "Jedzenie", "100.20"),
            utworz_transakcje("2026-10-03", "wydatek", "Jedzenie", "20.10"),
            utworz_transakcje("2026-11-01", "wydatek", "Transport", "9.00"),
        ]

    def test_kwota_z_przecinkiem_i_polskie_znaki(self):
        transakcja = utworz_transakcje(
            "2024-02-29", "wydatek", "  Żywność  ", "12,30", "  Śniadanie  "
        )
        self.assertEqual(transakcja["kwota"], Decimal("12.30"))
        self.assertEqual(transakcja["kategoria"], "Żywność")
        self.assertEqual(transakcja["opis"], "Śniadanie")

    def test_nieprawidlowe_kwoty(self):
        for kwota in ("", "abc", "0", "-5", "12.345", "NaN", "Infinity", "1,2.3", "1000000000.00"):
            with self.subTest(kwota=kwota), self.assertRaises(ValueError):
                utworz_transakcje("2026-10-01", "wydatek", "Inne", kwota)

    def test_duze_dozwolone_kwoty_nie_gubia_groszy(self):
        dane = [
            utworz_transakcje("2026-10-01", "przychod", "Praca", "999999999.99"),
            utworz_transakcje("2026-10-02", "wydatek", "Inne", "0.01"),
        ]
        self.assertEqual(podsumuj(dane)["saldo"], Decimal("999999999.98"))

    def test_nieprawidlowe_daty(self):
        for data in ("2026-02-29", "2026-13-01", "2026-10-32", "01.10.2026", "20261001"):
            with self.subTest(data=data), self.assertRaises(ValueError):
                utworz_transakcje(data, "wydatek", "Inne", "1.00")

    def test_nieprawidlowy_typ_lub_pusta_kategoria(self):
        for typ, kategoria in (("zakup", "Inne"), ("wydatek", "  ")):
            with self.subTest(typ=typ, kategoria=kategoria), self.assertRaises(ValueError):
                utworz_transakcje("2026-10-01", typ, kategoria, "1.00")

    def test_sprawdzanie_miesiaca(self):
        self.assertEqual(sprawdz_miesiac("2026-10"), "2026-10")
        self.assertEqual(sprawdz_miesiac(""), "")
        for miesiac in ("2026-00", "2026-13", "2026-1", "10-2026", "0000-10"):
            with self.subTest(miesiac=miesiac), self.assertRaises(ValueError):
                sprawdz_miesiac(miesiac)

    def test_podsumowanie_i_sumy_kategorii(self):
        wynik = podsumuj(self.transakcje)
        self.assertEqual(wynik["przychody"], Decimal("1500.00"))
        self.assertEqual(wynik["wydatki"], Decimal("129.30"))
        self.assertEqual(wynik["saldo"], Decimal("1370.70"))
        self.assertEqual(
            wynik["wydatki_kategorie"],
            {"Jedzenie": Decimal("120.30"), "Transport": Decimal("9.00")},
        )

    def test_podsumowanie_pustej_listy(self):
        self.assertEqual(
            podsumuj([]),
            {
                "przychody": Decimal("0"),
                "wydatki": Decimal("0"),
                "saldo": Decimal("0"),
                "wydatki_kategorie": {},
            },
        )

    def test_filtrowanie_laczy_warunki_i_ignoruje_wielkosc_liter_kategorii(self):
        wynik = filtruj_transakcje(
            self.transakcje, typ="wydatek", kategoria="JEDZENIE", miesiac="2026-10"
        )
        self.assertEqual(wynik, self.transakcje[1:3])
        self.assertEqual(filtruj_transakcje(self.transakcje, miesiac="2025-01"), [])

    def test_sortowanie_kwot_jest_liczbowe_i_nie_zmienia_danych(self):
        pierwotna_kolejnosc = list(self.transakcje)
        wynik = sortuj_transakcje(self.transakcje, wedlug="kwota")
        self.assertEqual(
            [transakcja["kwota"] for transakcja in wynik],
            [Decimal("9"), Decimal("20.10"), Decimal("100.20"), Decimal("1500")],
        )
        self.assertEqual(self.transakcje, pierwotna_kolejnosc)

    def test_sortowanie_dat_malejaco(self):
        wynik = sortuj_transakcje(self.transakcje, wedlug="data", malejaco=True)
        self.assertEqual(wynik, list(reversed(self.transakcje)))

    def test_zapis_i_odczyt_csv_z_opisem_zawierajacym_przecinek(self):
        dane = [
            utworz_transakcje(
                "2026-10-01", "wydatek", "Żywność", "0.10", 'Bułka, sok i "ser"'
            ),
            utworz_transakcje("2026-10-02", "wydatek", "Żywność", "0.20"),
        ]
        with tempfile.TemporaryDirectory() as katalog:
            sciezka = Path(katalog) / "nowy_katalog" / "dane.csv"
            zapisz_csv(dane, sciezka)
            odczytane = wczytaj_csv(sciezka)
        self.assertEqual(odczytane, dane)
        self.assertEqual(podsumuj(odczytane)["wydatki"], Decimal("0.30"))

    def test_odczyt_pliku_utf8_z_bom(self):
        with tempfile.TemporaryDirectory() as katalog:
            sciezka = Path(katalog) / "dane.csv"
            sciezka.write_text(
                "data,typ,kategoria,kwota,opis\n"
                "2026-10-01,wydatek,Żywność,12.30,Śniadanie\n",
                encoding="utf-8-sig",
            )
            wynik = wczytaj_csv(sciezka)
        self.assertEqual(wynik[0]["kategoria"], "Żywność")
        self.assertEqual(wynik[0]["kwota"], Decimal("12.30"))

    def test_brak_pliku_zglasza_blad_odczytu(self):
        with tempfile.TemporaryDirectory() as katalog:
            with self.assertRaises(OSError):
                wczytaj_csv(Path(katalog) / "brak.csv")

    def test_nieprawidlowy_naglowek_csv(self):
        for tresc in ("", "data,kwota\n2026-10-01,12.30\n"):
            with self.subTest(tresc=tresc), tempfile.TemporaryDirectory() as katalog:
                sciezka = Path(katalog) / "dane.csv"
                sciezka.write_text(tresc, encoding="utf-8")
                with self.assertRaises(ValueError):
                    wczytaj_csv(sciezka)

    def test_bledny_wiersz_csv_nie_jest_pomijany(self):
        bledne_wiersze = (
            "2026-10-02,wydatek,Inne,-2.00,Zwrot\n",
            "2026-10-02,wydatek,Inne,2.00\n",
            "2026-10-02,wydatek,Inne,2.00,Opis,nadmiar\n",
        )
        for wiersz in bledne_wiersze:
            with self.subTest(wiersz=wiersz), tempfile.TemporaryDirectory() as katalog:
                sciezka = Path(katalog) / "dane.csv"
                sciezka.write_text(
                    "data,typ,kategoria,kwota,opis\n"
                    "2026-10-01,przychod,Praca,100.00,Przykład\n" + wiersz,
                    encoding="utf-8",
                )
                with self.assertRaises(ValueError):
                    wczytaj_csv(sciezka)


if __name__ == "__main__":
    unittest.main()
