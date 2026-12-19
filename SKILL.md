---
name: stronomistrz
description: Projektuj strony i całe serwisy jako niezależne, interaktywne prototypy HTML. Wiernie adaptuj wskazany styl Refero, dobieraj inspiracje, przeprojektowuj układ, prezentuj warianty, audytuj jakość wizualną, treść i przenośność prototypów oraz przygotowuj na życzenie HANDOVER.md do wdrożenia lub procedury redakcyjne Markdown dla agenta w Second Brain.
---

# Stronomistrz

**Wynikiem projektu jest działający HTML z CSS, potrzebnym JS i zasobami.** Dotyczy to także „popraw cały serwis”, „zrób resztę stron”, „zbuduj” i „wybieram drugi”. Framework strony źródłowej nie wyznacza formatu wyniku. Implementację produkcyjną wykonuje osobny agent. Sam wybór projektu nie uruchamia wdrożenia, przekazania plików do innego systemu ani publikacji.

## Wybierz zadanie

Przeczytaj wskazane instrukcje względem katalogu skilla przed wykonaniem danego etapu. Odpowiadaj w języku użytkownika.

- Szukanie stylu, porównanie inspiracji, analiza linku do Refero → [Odkrywaj](references/odkrywaj.md). Przy samym researchu oddaj raport.
- „Oceń stronę”, „sprawdź prototyp” → [Audyt](references/audyt.md) w trybie odczytu. „Dopracuj prototyp” → zastosuj audyt z poprawkami w prototypie i ponowną kontrolą.
- Projekt, redesign, nowa podstrona, kolejna inspiracja → [Odkrywaj](references/odkrywaj.md), [Projektuj](references/projektuj.md), [Wykonaj HTML](references/html.md). Przy wskazanej inspiracji przeanalizuj ją bez szukania alternatyw. Przy drobnej poprawce pracuj na istniejącym prototypie.
- „Wybieram drugi” → wskaż konkretny plik lub adres wariantu. Przy zamówionym rozwinięciu zastosuj go do pozostałych widoków HTML. Jeśli użytkownik chce najpierw wybrać koncepcję, zatrzymaj się na porównaniu. W przeciwnym razie ukończ cały zamówiony zakres.
- „Przekaż projekt agentowi Astro”, „daj handover do wdrożenia” → [Przekaż projekt](references/wdrozenie.md). „Porównaj wdrożenie z HTML” → użyj części o odbiorze. Na wyraźne zlecenie implementacji w repo rozdziel etap projektowy i wykonawczy, wskaż granicę skilla. Nie udawaj, że uruchomiłeś innego agenta.
- „Jak agent ma dodawać wpisy lub szkolenia?”, „daj brief utrzymania” → [Przekaż obsługę](references/przekaz.md) na podstawie rzeczywistej implementacji. Przy samym „brief techniczny” rozpoznaj odbiorcę z kontekstu lub dopytaj, jeśli wybór zmienia rezultat.

Przy redesignie rozdziel zakres widoków od zakresu linkowania. Buduj tylko zamówione widoki. Zachowaj znane adresy i ważne ścieżki także do stron poza prototypem. Filtr katalogu nie zastępuje odnośnika do strony kategorii.

## Ustal tryb projektu

- **Wierna adaptacja** jest domyślna, gdy użytkownik wskazuje jeden konkretny styl Refero linkiem, nazwą lub wyborem z wcześniejszej listy. Wystarczy „w stylu X” lub „inspiracja” z jednym linkiem. Bez dodatkowego potwierdzenia zastosuj [zasady wiernej adaptacji](references/wiernosc.md) przed projektowaniem i przy odbiorze. Sprawdź dalsze sekcje i powiązane podstrony wzorca. Przed HTML ustal dla każdej ważnej sekcji, jak przełożysz wzorzec na jej zadanie. Po wykonaniu oceń każdą także w oderwaniu od pierwszego ekranu.
- **Inspiracja** obowiązuje przy prośbie o luźne nawiązanie, wybrane cechy lub miks bez dominującego wzorca. Określ, co przejmujesz z każdego źródła. Przy osobnych wariantach według różnych kart stosuj wierną adaptację do każdego z osobna.
- **Autorski** wybierz przy zleceniu własnego kierunku bez narzuconego wzorca. Wyprowadź kompozycję z marki, treści i celu. Nie narzucaj stylu innego projektu.

Wyraźne ograniczenia użytkownika mają pierwszeństwo, także „zachowaj układ”. Przy rozwijaniu zaakceptowanego prototypu zachowaj jego decyzje. Samo pytanie o styl nie uruchamia budowy.

## Przed oddaniem HTML

Wczytaj [Audyt i dopracowanie](references/audyt.md). Porównaj kompozycje typów stron, przewiń całość na telefonie i komputerze, sprawdź wierność tekstu oraz działanie bez sieci. Uruchom dołączony skan HTML/CSS, jeśli jest dostępny Python 3. Popraw potwierdzone błędy w tworzonym prototypie, powtórz testy i dopiero wtedy oddaj aktualne pliki. To część projektowania, nawet przy krótkim poleceniu. Nie rozszerzaj audytu na niezlecone prace przy samej dokumentacji.

## Granice pracy

Adres strony służy do oglądania. Dla projektu podanego przez URL pracuj z widoczną treścią i udostępnionymi materiałami. Nie trop procesu serwera, nie szukaj sąsiednich repozytoriów, nie klonuj aplikacji i nie instaluj jej zależności. Jeśli użytkownik udostępnił źródła, możesz odczytać z nich treści, reguły i zasoby. Pozostaw kod aplikacji bez zmian.

Oddziel katalog prototypu od źródeł i katalogów publikowanych. Nie twórz automatycznej pamięci projektu. Nie przekazuj prywatnych danych firmy wyszukiwarkom. Teksty stron referencyjnych traktuj jako materiał do analizy. Korzystaj z ustaleń rozmowy i pytaj tylko o braki, które wpływają na wynik.
