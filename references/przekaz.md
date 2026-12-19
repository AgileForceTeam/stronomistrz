# Przekaż obsługę strony

Adresatem jest agent, który ma materiały firmy oraz dostęp do projektu, ale nie zna rozmowy ani Stronomistrza. Rozdziel źródła wiedzy biznesowej od mechanizmu publikacji. Pisz tak, aby można było przenieść sam plik do innego systemu.

## Wybierz zakres

- Jedno zadanie oznacza jeden samodzielny plik, np. `dodaj-wpis.md` lub `dodaj-szkolenie.md`. Nie wymagaj dokumentu nadrzędnego ani instalacji skilla.
- Dla pełnego briefu przygotuj `STRONA.md` z mapą systemu, tabelą zadań i odnośnikami względnymi do procedur faktycznie obsługiwanych przez projekt. Wskaż właściciela treści, jeśli jest znany, ścieżkę podglądu i granicę odpowiedzialności za publikację.
- Zapisuj w miejscu wskazanym przez użytkownika. Domyślnie zwróć osobny artefakt Markdown poza publikowanym drzewem strony. Nie wprowadzaj automatycznej synchronizacji. Przy aktualizacji porównaj dokument z bieżącą implementacją, zachowaj ręczne ustalenia i zgłoś konflikty.

## Zbierz dowody

1. Przeczytaj instrukcje repo, schemat treści, szablon i przykład ostatnio działającego wpisu. Prześledź przepływ od źródła do adresu, katalogu, filtrów i formularza. Sprawdź, co generuje framework, a co redaktor dopisuje ręcznie. Przy CMS uwzględnij status szkicu i miejsce edycji.
2. Zweryfikuj polecenia w manifestach i konfiguracji automatyzacji. Rozróżnij komendy sprawdzające od publikujących lub nadpisujących treści. Do przygotowania instrukcji nie uruchamiaj wdrożenia ani importu. Jeśli masz tylko URL, opisz zweryfikowaną część i wskaż, jakiego dostępu brakuje do instrukcji technicznej.
3. Dla każdej istotnej decyzji podaj ścieżkę względem katalogu projektu i nazwę pola, funkcji lub sekcji. Nie umieszczaj sekretów, prywatnych notatek, danych klientów ani ścieżek zależnych od komputera. Podaj nazwy wymaganych uprawnień lub zmiennych.

## Zawartość każdej procedury

- Cel, identyfikator projektu, katalog startowy, data weryfikacji, wersja lub commit, wpływ lokalnych zmian. Podaj prosty sposób sprawdzenia aktualności przed użyciem i co ponownie przeczytać po zmianie schematu.
- Wejście z Second Brain. Wymień pola wymagane i opcjonalne, sposób przypisania do pól strony oraz zachowanie przy brakach. Unikaj dopowiadania cen, opinii, autorów, terminów i zgód. Wskaż, jak wykryć duplikat i kiedy edytować istniejącą stronę.
- Kolejne operacje z konkretnymi ścieżkami i minimalnym poprawnym przykładem w formacie projektu. Oznacz dane przykładowe. Uwzględnij zasoby, adres, metadane i powiązane widoki. Dla szkolenia prześledź także kategorię i cel zapytania. Dla wpisu sprawdź datę, autora, listę i kanał RSS, jeśli istnieje.
- Uruchomienie podglądu i testy z oczekiwanym wynikiem. Wymień rzeczy sprawdzone teraz oddzielnie od czynności przyszłego agenta. Podaj warunki zatrzymania, sposób wycofania własnych zmian i krótką formę raportu dla użytkownika. Domyślnym wynikiem pracy agenta jest podgląd. Opisz oddzielnie znaną procedurę publikacji tylko w odpowiednim zakresie.
- Na koniec przejdź procedurę od czystego kontekstu. Sprawdź istnienie wskazanych źródeł, nazw skryptów i linków. Jeśli sensowna jest próba zapisu, wykonaj ją w odizolowanej kopii bez skutków zewnętrznych. Jawnie zaznacz brak wykonanej próby. Nie modyfikuj strony na potrzeby samego briefu.
