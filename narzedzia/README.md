# Narzędzia archiwum

Skrypty, którymi archiwum zostało zebrane. Przydają się do jego odświeżenia albo do odtworzenia od zera.

| Plik | Do czego |
|---|---|
| `pobierz.py` | Pobiera pliki ze źródeł: strona bienaty, blog klonca80, załączniki elektroda.pl i microgeek.eu, filmy YouTube. Pomija pliki, które już są, dzieli filmy powyżej 95 MB na części i na końcu odświeża `SHA256SUMS`. |
| `manifest.csv` | Lista plików z forów i YouTube: adres źródła i miejsce w archiwum. |
| `importuj_pobrane.py` | Rozkłada do archiwum pliki pobrane przeglądarką pod nazwami `ca80_<źródło>_<id>__<nazwa>`. |
| `klonuj_zrodla.sh` | Klonuje 19 repozytoriów źródłowych do `zrodla/` w zarchiwizowanych wersjach. |

## Odświeżanie archiwum

`narzedzia/manifest.csv` zawiera listę wszystkich plików z forów i YouTube z adresem źródła i miejscem w archiwum. Brakujące pliki dociąga `narzedzia/pobierz.py`:

```bash
python3 narzedzia/pobierz.py --zrodlo bienata
python3 narzedzia/pobierz.py --zrodlo klonca80
python3 narzedzia/pobierz.py --zrodlo elektroda --cookies cookies.txt   # wymaga zalogowania
python3 narzedzia/pobierz.py --zrodlo microgeek --cookies cookies.txt   # wymaga zalogowania
python3 narzedzia/pobierz.py --zrodlo youtube                           # wymaga yt-dlp
```

`cookies.txt` to ciasteczka zalogowanej sesji wyeksportowane z przeglądarki (format Netscape); plik jest w `.gitignore`. Zamiast tego można pobrać załączniki zalogowaną przeglądarką pod nazwami `ca80_<źródło>_<id>__<nazwa>` i rozłożyć je poleceniem `python3 narzedzia/importuj_pobrane.py [folder]`.

