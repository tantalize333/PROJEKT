# Analizator budżetu

Prosty program konsolowy w Pythonie do analizy przychodów i wydatków. Pomaga odpowiedzieć na pytania: ile pieniędzy wpłynęło, ile wydano, jaki jest bilans i na jakie kategorie przeznaczono najwięcej pieniędzy.

Projekt łączy analizę danych z finansami osobistymi. Może służyć studentce, studentowi lub innej osobie, która chce obserwować swój budżet. Dane przykładowe są fikcyjne.

## Najważniejsze funkcje

1. Dodawanie przychodów i wydatków z datą, kategorią, kwotą oraz opisem.
2. Odczyt i zapis transakcji w plikach CSV.
3. Wyświetlanie listy transakcji.
4. Filtrowanie według typu, kategorii i miesiąca oraz sortowanie według daty lub kwoty.
5. Obliczanie przychodów, wydatków, bilansu i wydatków według kategorii, także dla wybranego miesiąca.

## Wymagania i uruchomienie

Potrzebny jest Python 3.12 lub nowszy oraz terminal. Program korzysta wyłącznie z biblioteki standardowej: nie wymaga instalacji pakietów przez `pip`, dostępu do Internetu, kont ani kluczy API.

Pobierz cały folder projektu (archiwum ZIP najpierw rozpakuj), a następnie otwórz terminal w tym folderze. W VS Code możesz wybrać **Terminal → New Terminal** po otwarciu folderu projektu.

Na macOS uruchom:

```bash
python3 --version
python3 main.py
```

Na Windowsie uruchom w PowerShellu lub wierszu polecenia:

```powershell
py -3 --version
py -3 main.py
```

Jeżeli Windows nie rozpoznaje polecenia `py`, sprawdź `python --version`, a następnie użyj `python main.py`. Jeżeli żadne polecenie nie działa, zainstaluj Python z [python.org](https://www.python.org/downloads/); podczas instalacji na Windowsie zaznacz dodanie Pythona do `PATH`.

Uruchomienie `main.py` z innego katalogu również działa, ponieważ ścieżki do danych są ustalane względem pliku programu. Przy pierwszym uruchomieniu program otwiera dane przykładowe. Po zapisaniu własnych danych kolejne uruchomienie otwiera `dane/moje_transakcje.csv`.

## Obsługa i przykład użycia

Wybierz numer z menu i zatwierdź klawiszem Enter:

| Opcja | Działanie |
| --- | --- |
| 1 | Wyświetlenie wszystkich transakcji |
| 2 | Dodanie transakcji |
| 3 | Filtrowanie i sortowanie |
| 4 | Podsumowanie finansów |
| 5 | Wczytanie pliku CSV |
| 6 | Zapisanie danych |
| 0 | Zakończenie programu |

Przykładowy scenariusz demonstracji:

1. Uruchom program i wybierz `1`, aby pokazać fikcyjne transakcje.
2. Wybierz `4`, aby zobaczyć przychody, wydatki, bilans i zestawienie kategorii.
3. Wybierz `2` i dodaj wydatek: data `2026-10-15`, typ `wydatek`, kategoria `Jedzenie`, kwota `20,50`, opis `Obiad`.
4. Ponownie pokaż podsumowanie: wydatki wzrosną o 20,50 zł, a bilans spadnie o 20,50 zł.
5. W opcji `3` pokaż wydatki w kategorii `Jedzenie`, a potem posortuj wynik według kwoty.
6. Wybierz `6`, aby zachować dane, i `0`, aby zakończyć. Po ponownym uruchomieniu sprawdź zapis.

Puste opcjonalne filtry oznaczają brak danego ograniczenia. Miesiąc wpisuj jako `RRRR-MM`, np. `2026-10`. Kwota musi być dodatnia i mieć najwyżej dziewięć cyfr przed oraz dwie cyfry po separatorze; podczas wpisywania można używać kropki lub przecinka. Błędne dane powodują wyświetlenie komunikatu. Przed wyjściem z niezapisanymi zmianami program ostrzega użytkownika.

W opcji `4` naciśnij Enter po pytaniu o miesiąc, aby zobaczyć całe podsumowanie. Po błędnym dodaniu transakcji wybierz ponownie opcję `2` i wpisz poprawne dane. Wczytanie CSV zastępuje listę zamiast dopisywać wiersze; błędny plik pozostawia dotychczasową listę bez zmian. Ścieżki wpisywane w opcji `5` są liczone względem katalogu terminala (można też podać pełną ścieżkę).

## Dane i sposób działania

Transakcje są przechowywane w pamięci jako **lista słowników**. Jeden słownik opisuje jedną operację. Plik CSV ma nagłówek i pięć kolumn:

```csv
data,typ,kategoria,kwota,opis
2026-10-15,wydatek,Jedzenie,20.50,Obiad
2026-10-16,przychod,Praca,500.00,Wynagrodzenie
```

Data ma format `RRRR-MM-DD`, a typ to `przychod` lub `wydatek`. W pliku kwoty zapisuje się z kropką; separatorem kolumn jest przecinek. Do wygodnego edytowania w arkuszu wybierz import CSV z kodowaniem UTF-8 i separatorem przecinkowym. Nie edytuj nagłówka.

Program sprawdza dane przy dodawaniu i odczycie pliku. Filtrowanie przechodzi po liście i wybiera transakcje spełniające warunki. Sortowanie korzysta z funkcji `sorted`. Podsumowanie sumuje kwoty w pętli, a wydatki grupuje w słowniku według kategorii. Bilans jest różnicą przychodów i wydatków. `Decimal` zapewnia dokładny zapis kwot dziesiętnych, np. 0,10 zł.

## Pliki i zastosowane narzędzia

- `main.py` — menu, pobieranie danych od użytkownika i prezentacja wyników.
- `finanse.py` — walidacja, operacje CSV, filtrowanie, sortowanie i obliczenia.
- `dane/przyklad.csv` — fikcyjne dane do demonstracji.
- `dane/moje_transakcje.csv` — własny zapis utworzony przez program; pomijany przez Git.
- `tests/` — automatyczne testy przy użyciu `unittest`.
- `PREZENTACJA.md` — przewodnik po kodzie i przygotowaniu do prezentacji.

Wykorzystano moduły standardowe `csv`, `datetime`, `decimal`, `pathlib` i `re` (sprawdzanie formatu tekstu); do testów użyto `unittest`. Nie ma frameworków, zewnętrznych bibliotek ani usług API. Edytor jest dowolny, np. VS Code.

## Testy

W folderze projektu wykonaj na macOS `python3 -m unittest discover -s tests -v`, a na Windowsie `py -3 -m unittest discover -s tests -v`. Testy sprawdzają logikę programu i obsługę niepoprawnych danych. Testy oraz demonstrację konsolową wykonano w środowisku Linux; uruchomienie na własnym Macu i docelowym Windowsie należy jeszcze sprawdzić przed zajęciami.

## Ograniczenia i możliwy rozwój

Program obsługuje jedną walutę: PLN. Nie łączy się z bankiem i nie jest narzędziem księgowym. Nie ma logowania, wykresów ani edycji i usuwania istniejących transakcji. Wszystkie wczytane transakcje mieszczą się w pamięci, więc projekt jest przeznaczony do niewielkich zbiorów danych. Używaj spójnych nazw kategorii: podsumowanie grupuje po dokładnej nazwie (np. `Jedzenie`), choć filtr ignoruje wielkość liter. Aby zacząć bez przykładów, wczytaj CSV zawierający sam nagłówek.

Możliwe rozszerzenia to limity wydatków dla kategorii, edycja i usuwanie transakcji oraz porównanie kilku miesięcy. Przed rozbudową warto samodzielnie prześledzić obecny kod i przećwiczyć opisane w `PREZENTACJA.md` drobne zmiany.
