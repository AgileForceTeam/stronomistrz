# Audyt i dopracowanie

**Rozróżnij dwa zlecenia.** Przy „oceń” lub „sprawdź” oddaj diagnozę bez edycji. Kiedy tworzysz lub dopracowujesz prototyp, popraw potwierdzone problemy w zakresie zadania i zweryfikuj wynik jeszcze raz przed dostarczeniem. Chroń zatwierdzoną treść, wybrany układ i zakres widoków.

Przy wskazanym wzorcu wykonaj kontrolę każdej sekcji według kroku 4 z [zasad adaptacji](wiernosc.md) w zakresie wybranego trybu. Przy audycie istniejącego HTML bez notatek odtwórz podstawę oceny z dostępnych materiałów. Oddziel obserwacje od przypuszczeń o intencjach projektanta. Jeśli wzorzec celowo powtarza układ, oceniaj, czy treść i akcje pozwalają rozróżnić funkcje stron. Nie wymuszaj innej kompozycji tylko dla urozmaicenia.

## 1. Obejrzyj projekt jako całość

Zestaw pierwsze ekrany różnych typów stron w tej samej skali. Dla każdego ustal, co odwiedzający ma zrozumieć, co może zrobić i który element wizualny mu pomaga. Porównaj z oryginałem i wybraną inspiracją.

- Zasłoń na chwilę nazwy, kolor i krój. Czy da się odróżnić funkcje strony głównej, katalogu i szczegółu? Jeśli różne zadania dostały taki sam panel danych, sprawdź, czy panel faktycznie skraca drogę do celu. Usuń zbędne powtórzenie lub zmień sposób prezentacji. Zachowaj wspólną nawigację, typografię i wzorce interakcji. Spójne szablony w obrębie jednej kategorii ułatwiają porównywanie.
- Na stronie głównej pomóż wybrać obszar. W katalogu sprawdź, jak szybko można dotrzeć do wyników i filtrów. Na stronie oferty pokaż, czego można doświadczyć, np. próbkę zadania. Parametry można wydzielić do pasa pod wstępem. To przykłady, nie obowiązkowy szablon.
- Sprawdź, co przekazuje grafika. Czy liczby, proporcje i jednostki zgadzają się z opisem? Przy nakładających się kategoriach nie przedstawiaj sumy przypisań jako liczby unikalnych ofert. Usuń pozorne dane i nieczytelne ozdobniki.

## 2. Przejdź stronę od początku do końca

Przewiń każdy typ widoku na komputerze i telefonie. Oglądaj też środek i dół w rzeczywistej skali po uruchomieniu animacji. Sprawdź wariant z ograniczonym ruchem, stany rozwinięte i pozycje po skoku do kotwicy. Zwróć uwagę na elementy stałe, także kontrolki prototypu.

Zanotuj kolejność sekcji i liczbę ekranów do głównej akcji, oferty lub programu. Wysokość dokumentu podzielona przez wysokość okna to pomoc w szukaniu problemów, bez uniwersalnego limitu. Dla długiego fragmentu określ, jaką nową informację wnosi. Łącz dublujące się opisy, skracaj nadmiar odstępów i dawaj bezpośrednie przejście do ważnych sekcji. Nie chowaj ceny, warunków ani kluczowych faktów tylko po to, żeby obniżyć wysokość. Pozostaw powtórzenie akcji, gdy oszczędza użytkownikowi powrót.

## 3. Sprawdź tekst i źródła

Uruchom z katalogu skilla `python3 scripts/audyt.py "/ścieżka/do/prototypu"` na gotowych plikach. Jeśli brakuje Pythona 3, wykonaj równoważny przegląd ręcznie. Skrypt czyta HTML i CSS w podanym folderze bez dostępu do sieci. Kod 0 oznacza brak sygnałów, 1 oznacza miejsca do oceny, 2 oznacza błędne wywołanie lub brak HTML. Sygnały nie są automatycznym nakazem zmiany.

- Przeczytaj tekst widoczny po renderowaniu, łącznie z rozwijanymi panelami, podpisami, etykietami wykresów, komunikatami i treścią wstawianą przez JS. Szukaj sklejonych zdań, powtórzeń, resztek encji, roboczych dopisków i uciętych słów. Sprawdź tytuły wszystkich stron. Po ostatniej podmianie tekstu wróć do zmienionej sekcji.
- Porównaj liczby, zakres usług, terminy, obietnice i podpisy z dostarczonym źródłem. Odróżnij informację wspólną dla kategorii od gwarancji konkretnej oferty. Przy sprzecznościach wskaż oba miejsca i pozostaw do decyzji właściciela.
- Zachowaj brzmienie i autorstwo opinii, również oryginalną pisownię. Nie poprawiaj cytatu po cichu. Zaznacz skrót i sprawdź, czy nie zmienił sensu. Odseparuj propozycje redakcyjne od zatwierdzonych faktów.

## 4. Przetestuj przenośność i działanie

Przenieś kopię lub rozpakuj finalne archiwum do nowego katalogu. Uruchom z dysku bez dostępu do sieci i z pustą pamięcią podręczną. Sprawdź fonty, obrazy, style, skrypty i linki wewnętrzne, również na podstronach. Skrypt wykrywa część odwołań statycznych. Nie wykonuje JS, nie weryfikuje linków nawigacyjnych, srcset, zgodności faktów ani faktycznego wyglądu.

Preferuj lokalne fonty i grafiki z prawem do dystrybucji oraz potrzebnymi licencjami. Jeśli dostępność praw jest niejasna, wybierz bezpieczny zamiennik i sprawdź polskie litery oraz łamanie nagłówków. Odróżniaj odnośnik zewnętrzny od zależności potrzebnej do renderowania. Ujawnij zależności, których nie udało się usunąć.

Przejdź główną ścieżkę klawiaturą i dotykiem. Sprawdź skrajne dane, pusty wynik, powrót po filtrze, błędy formularza i brak realnej wysyłki. Przetestuj typowe szerokości i okolice zmiany układu. Sprawdź przepełnienia, obrazy, konsolę i błędy ładowania.

### Czy zachowano drogi do treści?

Porównaj linki oryginału i prototypu w kontekście konkretnej strony. Uwzględnij mapowanie lokalnych plików na adresy docelowe. Rozróżnij działający widok, zachowany URL poza zakresem oraz zgubiony lub zmieniony cel. Samo wystąpienie adresu gdzieś w serwisie nie potwierdza zachowania drogi z oferty do artykułu. Sprawdź też, czy da się dojść do widoków zwykłą nawigacją bez technicznej mapy prototypu.

Przetestuj filtr i osobno link do strony grupy. Fragment URL może sterować stanem filtra przez JS. Sprawdź zachowanie po bezpośrednim otwarciu linku, zanim uznasz brak identyfikatora HTML za błąd. Przy pełnym redesignie porównaj pokrycie z dostępną mapą witryny i wyjaśnij różnice. Nie wnioskuj o indeksacji na podstawie lokalnego HTML.

## 5. Zakończ na podstawie dowodów

Priorytet mają zablokowane ścieżki, zniekształcenia treści, utracone zasoby i niedostępne kontrolki. Oddziel je od subiektywnych propozycji wizualnych. Podaj widok, lokalizację, wpływ i rekomendację lub wykonaną poprawkę. Po zmianie wspólnego komponentu sprawdź inne widoki, których dotyczy. Powtórz skan i testy zmienionych fragmentów, odśwież zrzuty i ZIP. Nie zatwierdzaj nieprzetestowanego zachowania. Jeśli coś blokuje test, podaj ograniczenie i wykonaj pozostałe sprawdzenia.

Do zwykłej odpowiedzi wystarczy krótki opis najważniejszych poprawek, wykonanych prób i pozostałych ograniczeń. Pełny raport w osobnym pliku twórz na życzenie.
