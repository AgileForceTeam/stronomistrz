# Przekazanie do wdrożenia

Na życzenie utwórz obok kompletnego HTML-u jeden przenośny plik `HANDOVER.md` dla wykonawcy. Dokumentuj wskazaną wersję i jej stan akceptacji. Jeżeli brak wybranego wariantu, nie zgaduj. Zapisz przykład jako propozycję lub zapytaj, który ma być wzorcem. Nie modyfikuj docelowej aplikacji.

## Co przekazać

- Wersja, data, względny punkt wejścia, sposób uruchomienia i lista plików. Dołącz zrzuty desktop i mobile z wymiarami, najlepiej także po otwarciu kluczowej interakcji. Wskaż, czego brakuje, gdy masz tylko obraz lub link.
- Podaj tryb projektu, link do wybranego wzorca, cechy do zachowania i świadome odstępstwa. Dla istotnych sekcji bez odpowiednika we wzorcu wskaż, które autorskie rozwiązania zostały zaakceptowane i jak zachowują się na telefonie. Wzorem dla wykonawcy jest zatwierdzony HTML. Późniejsze zmiany strony referencyjnej nie zmieniają projektu.
- Mapa docelowych URL, odpowiadających im widoków i współdzielonych elementów. Wymień elementy tylko do porównania, np. przełącznik wariantów. Odnotuj skróty i treści niewystępujące w prototypie, które trzeba zachować z oryginału.
- Dla częściowego prototypu odróżnij gotowe widoki od zachowanych adresów poza zakresem. Wskaż zmienione i nieustalone cele. Przy wdrożeniu zastąp lokalne ścieżki docelowymi URL i usuń przechwytywanie kliknięć demonstracyjnych. Pominięcie widoku w prototypie nie oznacza decyzji o usunięciu strony.
- Opisz dla każdego typu strony, które proporcje, kolejność, grafiki, typografia, zachowania i stany są istotne dla efektu. Wskaż konkretne klasy, zmienne, pliki, granice układu i zasady kadrowania. Wymień licencje, zamienniki oraz przykłady do podmiany.
- Rozdziel treść redakcyjną od mechaniki. Podaj źródła danych, wymagane pola, warianty i zachowanie przy brakach. Zaznacz, co jest propozycją, jeśli docelowy projekt nie był dostępny. Wskaż miejsca podłączenia formularzy, CMS, SEO, przekierowań i analityki.
- Pozostaw wykonawcy wybór komponentów, szablonów, formatów danych oraz mechanizmu renderowania. W Astro można np. generować podstrony ze wspólnego szablonu i Markdown, a interakcje obsłużyć skryptami. Nie wymagaj osobnego pliku HTML dla każdego wpisu w aplikacji. Zmiany techniczne mają zachować uzgodniony efekt. Każde proponowane uproszczenie wizualne opisz z przyczyną i wpływem przed jego przyjęciem.

## Odbiór wdrożenia

W handoverze opisz poniższy test. Przy zleceniu porównania wykonaj go na dostarczonym wzorcu i wdrożeniu.

1. Porównaj tę samą treść, stan danych, rozmiar okna, skalę i załadowane fonty. Ustabilizuj ruch. Wykonaj pary zrzutów na telefonie, desktopie i przy ważnych zmianach układu. Oddziel różnice treści od różnic projektu.
2. Zestaw widoki obok siebie lub nałóż je na siebie. Oceń pierwszy ekran i pełną stronę. Sprawdź łamanie nagłówków, wielkość grafik, rytm sekcji, odstępy, pozycję akcji, kolejność mobilną i czytelność. Odróżnij drobne różnice renderowania liter od utraty hierarchii.
3. Powtórz ścieżki użytkownika, w tym obsługę klawiaturą, filtry, stany otwarte, walidację i ograniczenie ruchu. Oddziel symulację od testów rzeczywistych integracji. Nie wysyłaj danych produkcyjnych podczas porównania.
4. Zapisz tabelę z widokiem, szerokością, oczekiwanym i rzeczywistym zachowaniem, dowodem oraz statusem. Wskaż istotne odstępstwa do poprawy i powtórnego sprawdzenia. Sam udany build nie potwierdza zgodności wizualnej.
