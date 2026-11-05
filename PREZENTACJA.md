# Przygotowanie do prezentacji projektu

Ten plik pomaga prześledzić program i przygotować własne wyjaśnienia. Przed oddaniem projektu uruchom go, przeczytaj kod oraz samodzielnie wykonaj choć jedną małą zmianę. Jeżeli nie rozumiesz fragmentu, przećwicz go osobno na kilku przykładowych danych.

## Krótki opis projektu

„Analizator budżetu to program konsolowy do analizy finansów osobistych. Użytkownik dodaje przychody i wydatki albo wczytuje je z pliku CSV. Program pozwala przeglądać i filtrować transakcje oraz oblicza bilans i wydatki według kategorii. Wyniki są wyświetlane w terminalu, a dane można zapisać w pliku.”

Problem praktyczny: sama lista zakupów nie pokazuje od razu łącznych wydatków. Program podlicza je i ułatwia sprawdzenie, na co przeznaczono pieniądze. Przykładowym użytkownikiem jest osoba planująca miesięczny budżet studencki.

## Proponowany przebieg demonstracji

1. Uruchom `main.py` i pokaż dane przykładowe.
2. Wyświetl podsumowanie. Wyjaśnij, że **bilans = przychody − wydatki**.
3. Dodaj wydatek i pokaż, jak zmieniło się podsumowanie.
4. Pokaż filtr kategorii oraz sortowanie po kwocie.
5. Wpisz błędną kwotę lub datę i wyjaśnij komunikat walidacji.
6. Zapisz dane, zakończ i uruchom program ponownie, aby pokazać trwałość zapisu.
7. Otwórz `finanse.py`, omów wybraną funkcję, a następnie pokaż README.

Sprawdź demonstrację wcześniej na komputerze, którego użyjesz na zajęciach. Miej cały folder projektu, a nie tylko `main.py`.

## Jak prześledzić kod

**`main.py`:** zacznij od funkcji `main`. Odszukaj pętlę menu, odczyt wyboru i wywołania funkcji z `finanse.py`. Porównaj każdą opcję menu z zachowaniem widocznym po uruchomieniu programu.

**Lista słowników:** lista przechowuje wiele transakcji, a słownik zawiera nazwane pola jednej transakcji. Przykładowo `transakcja["kategoria"]` odczytuje kategorię. Dopisanie elementu do listy nie zapisuje jeszcze pliku na dysku.

**`utworz_transakcje`:** sprawdza dane jednej operacji i buduje słownik. Prześledź poprawną kwotę, błędną datę oraz pustą kategorię. Wyjaśnij, dlaczego ta sama walidacja jest przydatna zarówno dla klawiatury, jak i pliku CSV.

`re.fullmatch` sprawdza, czy cały tekst pasuje do wzorca. W kwocie `[0-9]{1,9}` oznacza od jednej do dziewięciu cyfr, `[.,]` oznacza kropkę lub przecinek, a `{1,2}` dopuszcza jedną lub dwie cyfry groszy. Znak `?` po nawiasie pozwala pominąć część dziesiętną. Dzięki temu `12`, `12.5` i `12,50` są poprawne, a `12.345` i `abc` nie.

**`wczytaj_csv` i `zapisz_csv`:** zamieniają dane między plikiem tekstowym a listą słowników. Moduł `csv` obsługuje podział na kolumny, w tym opisy zawierające przecinki. Przy odczycie kwota tekstowa zostaje zamieniona na `Decimal`, przy zapisie znów staje się tekstem.

**`filtruj_transakcje`:** przechodzi po transakcjach i sprawdza warunki. Kilka podanych filtrów musi być spełnionych jednocześnie. Pusty filtr nie ogranicza wyniku. Sprawdź to na trzech transakcjach zapisanych na kartce.

**`sortuj_transakcje`:** korzysta z `sorted`, które tworzy uporządkowaną listę. Klucz sortowania wskazuje datę lub kwotę. Daty w stałym formacie `RRRR-MM-DD` można porównywać jako tekst, ponieważ najpierw występuje rok, potem miesiąc i dzień.

**`podsumuj`:** przechodzi po liście, dodaje przychody i wydatki oraz grupuje wydatki według kategorii. Dla każdej nowej kategorii powstaje wpis w słowniku; kolejne wydatki zwiększają jej sumę. Prześledź ręcznie przykład: przychód 100 zł, wydatki 20 zł i 15 zł dają bilans 65 zł.

**Obsługa błędów:** odszukaj `try` i `except`. Logika może zgłosić `ValueError`, a interfejs wyświetla zrozumiały komunikat. Błąd pliku, np. brak wskazanej ścieżki, jest innym rodzajem problemu niż błędna kwota.

## Typowe pytania i wskazówki do odpowiedzi

| Pytanie | Co warto wyjaśnić |
| --- | --- |
| Dlaczego lista i słowniki? | Lista przechowuje wiele operacji, słowniki pozwalają odwoływać się do pól po nazwach. |
| Dlaczego `Decimal`, a nie `float`? | Kwoty wymagają dokładnych wartości dziesiętnych; `float` może tworzyć drobne przybliżenia. |
| Dlaczego kwota wydatku jest dodatnia? | O tym, czy kwota zwiększa czy zmniejsza bilans, decyduje pole `typ`. |
| Gdzie jest własna logika? | W sprawdzaniu danych, warunkach filtrowania, podziale na typy i sumowaniu kategorii. |
| Co robi biblioteka `csv`? | Czyta i zapisuje format pliku; sama nie oblicza bilansu ani nie analizuje wydatków. |
| Dlaczego dwa pliki Pythona? | `main.py` obsługuje rozmowę z użytkownikiem, a `finanse.py` przechowuje obliczenia łatwe do osobnego testowania. |
| Co się dzieje po zamknięciu programu? | Dane w pamięci znikają; zapisany plik pozostaje na dysku. |
| Jakie są ograniczenia? | Jedna waluta, małe pliki, brak połączenia z bankiem, brak edycji i usuwania. |

Nie ucz się odpowiedzi na pamięć. Dla każdego pytania odszukaj fragment kodu, który potwierdza wyjaśnienie.

## Małe zmiany do samodzielnego przećwiczenia

- Zmień tekst powitania i sprawdź rezultat.
- Dopisz do pliku przykładowego transakcję w nowej kategorii. Przewidź podsumowanie przed uruchomieniem.
- Dodaj w podsumowaniu komunikat, czy bilans jest dodatni, zerowy czy ujemny.
- Wyświetl liczbę przychodów obok obecnej liczby wszystkich transakcji. Użyj pętli i warunku sprawdzającego pole `typ`.

Po zmianie uruchom program i istniejące testy. Porównaj wynik z własnymi obliczeniami. Jeżeli zmiana wpływa na dane, pracuj na kopii pliku CSV.

## Co przygotować przed zajęciami

- Działający Python 3.12 lub nowszy i sprawdzone polecenie uruchomienia.
- Cały folder projektu z kodem, README i danymi przykładowymi.
- Własne wyjaśnienie jednej funkcji obliczeniowej oraz jednej walidacji.
- Krótki scenariusz demonstracji, także z błędnym wejściem.
- Informację, co jest już zaimplementowane, a co stanowi pomysł na dalszy rozwój.
