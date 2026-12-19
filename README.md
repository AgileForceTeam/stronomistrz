# Stronomistrz 0.5

Stronomistrz projektuje strony w przenośnym HTML, CSS i JS. Gdy podasz adres serwisu i inspirację, przygotuje niezależny prototyp. Implementacją w Astro, CMS lub innym środowisku zajmuje się osobny agent.

Na życzenie możesz otrzymać [HANDOVER.md dla wykonawcy](references/wdrozenie.md) z kryteriami porównania wdrożenia z prototypem. Po wdrożeniu możesz zamówić osobne [procedury redakcyjne dla Second Brain](references/przekaz.md) na podstawie gotowego projektu.

Skopiuj katalog zawierający [SKILL.md](SKILL.md) do `~/.codex/skills/stronomistrz` albo do `.agents/skills/stronomistrz` w wybranym projekcie. Zachowaj podkatalogi. W Claude Code możesz użyć katalogu projektu `.claude/skills/stronomistrz` i polecenia `/stronomistrz`. W nowej sesji Codex użyj nazwy `$stronomistrz` z poleceniem.

- „Poszukaj w Refero inspiracji dla strony szkoleń B2B. Pokaż dwa warianty na naszej treści”.
- „Jak wyglądałby blog w stylu drugiej wersji? Pokaż listę i artykuł”.
- „Rozwiń wybrany wariant na cały serwis w HTML. Dołącz HANDOVER.md dla agenta Astro”.
- „Daj jeden plik Markdown dla agenta z Second Brain, jak dodać szkolenie”.
- „Porównaj instrukcję z aktualnym repo i zaktualizuj tylko zmienione kroki”.

Nie wymaga instalacji innych skilli. Dostęp do stron, edycji i testów zależy od narzędzi agenta. Dokumentacja powstaje na żądanie i działa poza projektem, bez historii rozmowy. Projekt nie zawiera bazy Refero ani materiałów klientów.

## Tryby projektu

- **Wierna adaptacja** działa domyślnie po wskazaniu jednego stylu Refero. Wystarczy „Przeprojektuj naszą stronę w stylu [link do karty]. Pokaż główną, katalog i jedno szkolenie”. Agent porówna układ, typografię, ilustracje i rytm sekcji z [wybranym wzorcem](references/wiernosc.md).
- **Inspiracja** pozwala odejść od wzorca. Przykład polecenia „Z tej karty weź tylko kolor i typografię. Układ zaprojektuj od nowa”.
- **Autorski** daje swobodę zaprojektowania własnego kierunku. Przykład polecenia „Zaprojektuj autorską stronę na podstawie naszej marki i oferty”.

## Co zmienia wersja 0.5

Przy wskazaniu jednego stylu Refero wystarczy dotychczasowe polecenie. Agent sprawdza też dalsze sekcje i powiązane podstrony marki. Gdy dostępny jest wyłącznie pierwszy ekran, wyprowadza z niego zasady dla reszty strony. W podsumowaniu wskazuje, które rozwiązania wynikają z obserwacji, a które zaprojektował sam.

Przy ważnej sekcji bez bezpośredniego wzorca agent rozważa dwie kompozycje na rzeczywistej treści. Następnie sprawdza gotową sekcję osobno i w kontekście całej strony, również na telefonie. Szczegóły opisują [zasady wiernej adaptacji](references/wiernosc.md). Ta część oceny wymaga oględzin w przeglądarce.

## [Audyt i dopracowanie](references/audyt.md)

Każdy nowy prototyp przechodzi kontrolę kompozycji, długości strony na telefonie, treści, interakcji i działania offline. Przy aktualizacji zastąp cały katalog skilla i rozpocznij nową sesję. Przykładowe polecenia dla istniejących plików:

- „Oceń prototyp i wskaż problemy bez edycji”.
- „Dopracuj te trzy widoki, zachowaj styl i sprawdź wynik ponownie”.

Z katalogu skilla można też wykonać sam skan plików bez instalacji zależności.

```sh
python3 scripts/audyt.py "/ścieżka/do/prototypu"
```

Skrypt zgłasza podejrzane powtórzenia, uszkodzone encje oraz część brakujących i zewnętrznych zasobów. Kod 1 sygnalizuje miejsca do sprawdzenia. Ocena projektu wymaga także przejścia strony w przeglądarce.

## Prototyp części serwisu

Przy zleceniu trzech widoków powstają trzy widoki. Zachowujemy znane adresy do pozostałych stron i oznaczamy je jako poza prototypem. Filtry katalogu mogą współistnieć z linkami do kategorii. Audyt odróżnia pominięty widok od utraconego odnośnika.

## Inspiracje

- [Meng To](https://github.com/MengTo/Skills) — landing-page, design-first-ui-prompting, no-ai-design-slop, audit-ai-design-slop, animation-systems, iterate-until-verified.
- [Emil Kowalski](https://github.com/emilkowalski/skills) — prototype, animate, animation-performance, emil-design-eng, break-ui.
- [Miodkuj](https://github.com/bartekpucek/miodkuj) i [Scroll Craft](https://github.com/nateherkai/scroll-craft).
- [Refero Styles](https://styles.refero.design/) jako zewnętrzne źródło inspiracji.

[Licencja MIT](LICENSE) dotyczy plików Stronomistrza.
