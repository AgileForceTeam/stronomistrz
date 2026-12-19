# Wykonaj i sprawdź prototyp

## Format

Domyślnie utwórz osobny katalog z punktem wejścia `index.html`. Dla serwisu dodaj powiązane strony i współdzielone zasoby z odnośnikami względnymi. Jeden widok może być pojedynczym samowystarczalnym plikiem. Możesz wygenerować statyczny HTML skryptem. Odbiorca otwiera wynik bez instalowania pakietów, dostępu do starego serwera i kompilacji.

Używaj semantycznego HTML, CSS i zwykłego JS. Dobieraj SVG, Canvas, zdjęcia, wideo i fonty do potrzeb oraz praw do zasobów. Zachowaj edytowalny tekst. Nie spłaszczaj strony do obrazu. Unikaj pobierania danych przez fetch z lokalnych plików. Jeżeli funkcja wymaga serwera, przygotuj lokalną demonstrację, opisz ograniczenie i oddziel ją od przyszłej integracji. Nie przenoś skryptów śledzących ani czynnych formularzy z serwisu.

## Działanie

- Zbuduj istotne interakcje i ich stany. Menu, odnośniki katalogu, filtry, rozwijane sekcje i powrót powinny prowadzić do rzeczywistego wyniku. Dla formularza pokaż walidację i oznaczoną symulację bez wysyłki. Nie wyświetlaj fałszywego potwierdzenia dostarczenia. Rozróżnij linki zewnętrzne, widoki przykładowe i niedostępne treści.
- Między gotowymi widokami stosuj działające ścieżki względne. Dla znanych stron poza zakresem zachowaj docelowy URL w `href` zamiast `#`. W wersji lokalnej możesz przechwycić zwykłe kliknięcie i pokazać komunikat z adresem. Znane linki zewnętrzne pozostaw bez zmian. Jeśli celu nie znasz, zaznacz brak i nie zgaduj adresu. Dla akcji bez nawigacji używaj przycisków.
- Zachowaj zatwierdzoną treść. Redaguj z zachowaniem faktów, naturalnego języka i głosu firmy. Nie dopowiadaj cen, opinii ani obietnic. Sprawdź polskie znaki, długie tytuły, puste wyniki, brak zdjęcia i różne długości opisów.
- Przy wariantach umożliw porównanie tej samej treści, zachowaj poprzednie wersje i udostępnij wybrany widok bezpośrednio. Przełącznik powinien działać klawiaturą i dotykiem, bez zasłaniania treści, przechwytywania pisania czy wchodzenia do przekazywanego projektu.
- Zaplanuj kompozycję mobilną według ważności treści. Sprawdź etykiety, fokus, kontrast, hierarchię nagłówków i czytelność wykresów. Ruch ma objaśniać zmianę stanu lub rozwijać motyw. Obsłuż ograniczenie ruchu i dostęp do informacji bez najechania myszą.

## Odbiór

Przed przekazaniem wykonaj [audyt projektu](audyt.md) na gotowym prototypie. Wykorzystaj wyniki już wykonanych kontroli.

Oddaj link do HTML i podglądy w rozmowie. Przy wielu plikach przygotuj także przenośne archiwum. Podaj zakres pokrycia, symulacje, zastosowane zamienniki i wykonane testy. Jeśli nie masz przeglądarki, nie deklaruj oceny wizualnej. Na tym zakończ, chyba że zamówiono też dokumentację.
