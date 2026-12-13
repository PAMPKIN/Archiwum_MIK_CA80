# Archiwum MIK CA80

Zbiór materiałów o **CA80** – edukacyjnym mikrokomputerze na procesorze Z80 (U880), zaprojektowanym przez **Stanisława Gardynika** i sprzedawanym przez jego firmę MIK jako zestaw do samodzielnego montażu od 1984 r., razem z serią zeszytów MIK uczących elektroniki i programowania.

Archiwum zbiera w jednym miejscu to, co dotąd było rozproszone po forach, blogach i repozytoriach: książki, schematy, obrazy ROM, programy, zdjęcia, filmy i odnośniki – z zachowaniem informacji, skąd każdy plik pochodzi.

## Od czego zacząć

| Szukasz… | Zajrzyj do |
|---|---|
| Książek MIK01–MIK11 | [`dokumentacja/MIK/`](dokumentacja/MIK) – spis z tytułami |
| Schematów | [`materialy/elektroda/13003961_schematy_ca80.pdf`](materialy/elektroda/13003961_schematy_ca80.pdf) (stary CA80), [MIK05B](dokumentacja/MIK/MIK05B.pdf), [MIK290](materialy/microgeek/t2227_12014_CA80_MIK290_schemat.pdf) |
| Monitora CA80 (EPROM) | [`rom/`](rom) – 12 obrazów z opisem i sumami, listing w [MIK08](dokumentacja/MIK) |
| Emulatora | [technic0/CA80](https://github.com/PAMPKIN/ca80-technic0-CA80) (Python), [andrzejlisek/CA80](https://github.com/PAMPKIN/ca80-andrzejlisek-CA80) (C++/Qt) |
| Budowy klonu | [CloneFactory](https://github.com/PAMPKIN/ca80-ZegarNotAvailable-CloneFactory) i [blog Klon CA80](materialy/klonca80/README.md) Sławka Zegara |
| Programów w asemblerze i C | [bienata/CA80](https://github.com/PAMPKIN/ca80-bienata-CA80), [bienata/CA80_sdcc](https://github.com/PAMPKIN/ca80-bienata-CA80_sdcc), [`materialy/microgeek/`](materialy/microgeek) |

## Zawartość

| Katalog | Zawartość | Plików |
|---|---|---|
| [`dokumentacja/MIK/`](dokumentacja/MIK) | Skany zeszytów MIK01–MIK11 (pełna i zmniejszona rozdzielczość), MIK05B, MIK08 w kilku wersjach | 22 |
| [`rom/`](rom) | Obrazy EPROM: monitor CA80 w kilku wersjach, C800, C930, warianty z RTC, ROM klonu CloneFactory | 12 |
| [`materialy/elektroda/`](materialy/elektroda) | Załączniki z wątku [„komputer MIK CA80 – reanimacja”](https://www.elektroda.pl/rtvforum/topic2697585.html): schematy, zrzuty ROM, źródła, nagrania kaset, RS-232, skany MIK w RAR. Nazwa zaczyna się od numeru posta. | 94 (+19 skanów MIK) |
| [`materialy/microgeek/`](materialy/microgeek) | Załączniki z 38 tematów na [microgeek.eu](https://microgeek.eu): MikSID, CA82, magnetofon, LCD, flash, SDCC, Gerbery płytek. Nazwa: `t<temat>_<załącznik>_…`. | 113 |
| [`materialy/klonca80/`](materialy/klonca80) | Kopia bloga [Klon CA80](https://klonca80.blogspot.com/): 114 wpisów jako HTML ze zdjęciami w pełnej rozdzielczości ([spis](materialy/klonca80/README.md)) | 601 |
| [`materialy/bienata/`](materialy/bienata) | Kopia stron [bienaty (taszy)](http://bienata.kabema.waw.pl/ca801.php) o CA80: HTML, zdjęcia, nagrania audio, artykuł taszy w PDF; pliki niedostępne już na serwerze odtworzone z Wayback Machine | 465 |
| [`materialy/youtube/`](materialy/youtube) | 17 publicznych filmów o CA80 oraz w [`bienata/`](materialy/youtube/bienata) 41 niepublicznych filmów osadzonych na stronie bienaty – w 720p, z miniaturą, metadanymi i napisami, jeśli były ([spis](katalog/youtube.md)). Film dłuższy niż limit GitHuba jest podzielony na części `… - czesc 00.mkv`, `01`… | 58 filmów |
| [`zrodla/`](zrodla) | 19 repozytoriów GitHub innych autorów – forki na tym koncie z opisem i zarchiwizowanym commitem | – |
| [`katalog/`](katalog) | Spisy źródeł z linkami do oryginałów: [elektroda](katalog/elektroda.md), [microgeek](katalog/microgeek.md), [blog](katalog/klonca80-blog.md), [bienata](katalog/bienata.md), [YouTube](katalog/youtube.md), [inne](katalog/inne.md) | – |
| [`narzedzia/`](narzedzia) | Skrypty, którymi archiwum zostało zebrane i którymi można je odświeżyć | – |
| `SHA256SUMS` | Sumy kontrolne wszystkich plików w `dokumentacja/`, `materialy/` i `rom/` | – |

## Pobranie archiwum

Repozytorium ma ok. 2 GB. Najszybciej pobrać tylko najnowszą wersję:

```bash
git clone --depth 1 https://github.com/PAMPKIN/Archiwum_MIK_CA80
cd Archiwum_MIK_CA80
sha256sum -c SHA256SUMS --quiet    # sprawdzenie plików
./narzedzia/klonuj_zrodla.sh       # opcjonalnie: 19 repozytoriów źródłowych do zrodla/
```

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

## Czego brakuje

- 4 pliki ze strony bienaty, których nie ma ani na serwerze, ani w Wayback Machine: `ca80/book_mik04.jpg`, `ca80/0848_001.jpg`, `ca80/0848_002.jpg` (stara domena bienata.waw.pl) i `ca80/print_LOAD.55.slow35.synch2.prg.eof.wav`.
- Pozostałe wątki o CA80 na elektroda.pl i archiwalne artykuły prasowe – lista w [`katalog/inne.md`](katalog/inne.md).
- Plik `materialy/elektroda/16458494_Wysyacz_9600.exe` to archiwalny program dla Windows z forum – nie był sprawdzany ani uruchamiany.

## Prawa autorskie

Zeszyty MIK, schematy i oprogramowanie monitora CA80 są dziełami Stanisława Gardynika / firmy MIK. Pozostałe materiały należą do ich autorów i są objęte licencjami podanymi w źródłach (np. CloneFactory i technic0 – MIT, andrzejlisek – GPL-3.0). Archiwum ma charakter historyczny i niekomercyjny; jeśli jesteś właścicielem praw i chcesz usunięcia materiału, otwórz [issue](https://github.com/PAMPKIN/Archiwum_MIK_CA80/issues).

## Podziękowania

Materiały zebrali i udostępnili: Sławek Zegar (CloneFactory, blog Klon CA80), tasza/bienata, damik i pozostali uczestnicy wątku na elektroda.pl, użytkownicy microgeek.eu, Andrzej Lisek oraz autorzy repozytoriów technic0, Kris-Sekula, lskrzypczak, Roman-tor, kecajtop i stewor.
