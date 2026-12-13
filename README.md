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
| Budowy klonu | [CloneFactory](https://github.com/PAMPKIN/ca80-ZegarNotAvailable-CloneFactory) i [blog Klon CA80](materialy/klonca80/README.md) Sławomira Zegarlińskiego (Zegar, Orologgio) |
| Programów w asemblerze i C | [bienata/CA80](https://github.com/PAMPKIN/ca80-bienata-CA80), [bienata/CA80_sdcc](https://github.com/PAMPKIN/ca80-bienata-CA80_sdcc), [`materialy/microgeek/`](materialy/microgeek) |

## Zawartość

| Katalog | Zawartość | Plików |
|---|---|---|
| [`dokumentacja/MIK/`](dokumentacja/MIK) | Skany zeszytów MIK01–MIK11 (pełna i zmniejszona rozdzielczość), MIK05B, MIK08 w kilku wersjach | 22 |
| [`rom/`](rom) | Obrazy EPROM: monitor CA80 w kilku wersjach, C800, C930, warianty z RTC, ROM klonu CloneFactory | 12 |
| [`materialy/elektroda/`](materialy/elektroda) | Załączniki z wątku [„komputer MIK CA80 – reanimacja”](https://www.elektroda.pl/rtvforum/topic2697585.html): schematy, zrzuty ROM, źródła, nagrania kaset, RS-232, skany MIK w RAR. Nazwa zaczyna się od numeru posta. W podfolderach kopie dwóch kolejnych wątków ze stronami, załącznikami i zdjęciami: [`topic3568896/`](materialy/elektroda/topic3568896) – „CA80 reaktywacja” Sławomira Zegarlińskiego ([spis](katalog/elektroda-reaktywacja.md)) i [`topic3205407/`](materialy/elektroda/topic3205407) – „Historia firmy Stanisława Gardynika” z udziałem samego autora ([spis](katalog/elektroda-historia-mik.md)). | 94 (+19 skanów MIK) + 2 wątki: 53 załączniki, 212 zdjęć |
| [`materialy/microgeek/`](materialy/microgeek) | Załączniki z 38 tematów na [microgeek.eu](https://microgeek.eu): MikSID, CA82, magnetofon, LCD, flash, SDCC, Gerbery płytek. Nazwa: `t<temat>_<załącznik>_…`. | 113 |
| [`materialy/klonca80/`](materialy/klonca80) | Kopia bloga [Klon CA80](https://klonca80.blogspot.com/): 114 wpisów jako HTML ze zdjęciami w pełnej rozdzielczości ([spis](materialy/klonca80/README.md)) | 601 |
| [`materialy/bienata/`](materialy/bienata) | Kopia stron [bienaty (taszy)](http://bienata.kabema.waw.pl/ca801.php) o CA80: HTML, zdjęcia, nagrania audio, wszystkie 17 artykułów taszy w PDF (w tym „Bezdotykowa klawiatura do CA80”, EdW 5/2019); pliki niedostępne już na serwerze odtworzone z Wayback Machine | 483 |
| [`materialy/edw/`](materialy/edw/README.md) | Numery „Elektroniki dla Wszystkich” udostępnione bezpłatnie przez wydawcę (źródło: elportal.pl): EdW 6/2019 z wzmianką o MIK03 i CA-80. Numery z archiwum prenumeratorów nie są kopiowane – opis w [`katalog/edw.md`](katalog/edw.md). | 1 |
| [`materialy/youtube/`](materialy/youtube) | 17 publicznych filmów o CA80 oraz w [`bienata/`](materialy/youtube/bienata) 41 niepublicznych filmów osadzonych na stronie bienaty – w 720p, z miniaturą, metadanymi i napisami, jeśli były ([spis](katalog/youtube.md)). Film dłuższy niż limit GitHuba jest podzielony na części `… - czesc 00.mkv`, `01`… | 58 filmów |
| [`zrodla/`](zrodla) | 19 repozytoriów GitHub innych autorów – forki na tym koncie z opisem i zarchiwizowanym commitem | – |
| [`katalog/`](katalog) | Spisy źródeł z linkami do oryginałów: [elektroda](katalog/elektroda.md), [microgeek](katalog/microgeek.md), [blog](katalog/klonca80-blog.md), [bienata](katalog/bienata.md), [publikacje taszy](katalog/tasza.md), [CA80 i MIK w EdW 2006–2024](katalog/edw.md), wątki [„CA80 reaktywacja”](katalog/elektroda-reaktywacja.md) i [„Historia firmy”](katalog/elektroda-historia-mik.md), [YouTube](katalog/youtube.md), [inne](katalog/inne.md) | – |
| [`narzedzia/`](narzedzia) | Skrypty, którymi archiwum zostało zebrane i którymi można je odświeżyć ([opis](narzedzia/README.md)) | – |
| `SHA256SUMS` | Sumy kontrolne wszystkich plików w `dokumentacja/`, `materialy/` i `rom/` | – |

## Pobranie archiwum

Repozytorium ma ok. 2 GB. Najszybciej pobrać tylko najnowszą wersję:

```bash
git clone --depth 1 https://github.com/PAMPKIN/Archiwum_MIK_CA80
cd Archiwum_MIK_CA80
sha256sum -c SHA256SUMS --quiet    # sprawdzenie plików
./narzedzia/klonuj_zrodla.sh       # opcjonalnie: 19 repozytoriów źródłowych do zrodla/
```

## Czego brakuje

- 3 pliki ze strony bienaty, których nie ma ani na serwerze, ani w Wayback Machine: `ca80/0848_001.jpg`, `ca80/0848_002.jpg` (stara domena bienata.waw.pl) i `ca80/print_LOAD.55.slow35.synch2.prg.eof.wav`.
- Archiwalne artykuły prasowe o CA80 z lat 80. (archive.org nie odpowiadał na wyszukiwanie w treści) i numery EdW sprzed 2006 r. – szczegóły w [`katalog/inne.md`](katalog/inne.md). Numery EdW 2006–2024 zostały przejrzane, wyniki w [`katalog/edw.md`](katalog/edw.md).
- Plik `materialy/elektroda/16458494_Wysyacz_9600.exe` to archiwalny program dla Windows z forum – nie był sprawdzany ani uruchamiany.

## Zgoda autora

Stanisław Gardynik napisał 18 stycznia 2024 r. na elektroda.pl ([post #437](https://www.elektroda.pl/rtvforum/viewtopic.php?p=20916937#20916937) w wątku „komputer MIK CA80 – reanimacja”), gratulując zestawu PCB klonu CA80 wystawionego na Allegro, że daje bezpłatną zgodę:

- na sprzęt CA80, czyli budowanie jego klonów,
- na bezpłatne kopiowanie wszystkich swoich programów z okresu CA80, także zmodyfikowanych,
- oraz – jego słowami – „na działalność zarobkową z tym związaną”, czyli także na komercyjną produkcję i sprzedaż.

Ten sam autor podpisuje się imieniem i nazwiskiem także w innych postach w tym wątku (np. [#405](https://www.elektroda.pl/rtvforum/viewtopic.php?p=19890558#19890558)).

## Prawa autorskie

Twórcą CA80, zeszytów MIK, schematów i oprogramowania monitora jest Stanisław Gardynik / firma MIK. Na sprzęt i programy z okresu CA80 autor udzielił bezpłatnej zgody opisanej wyżej; jego wypowiedź nie wspomina wprost o tekstach zeszytów MIK. Pozostałe materiały należą do ich autorów i są objęte licencjami podanymi w źródłach (np. CloneFactory i technic0 – MIT, andrzejlisek – GPL-3.0). Archiwum ma charakter historyczny i niekomercyjny; jeśli jesteś właścicielem praw i chcesz usunięcia materiału, otwórz [issue](https://github.com/PAMPKIN/Archiwum_MIK_CA80/issues).

## Podziękowania

Materiały zebrali i udostępnili: Sławomir Zegarliński – Zegar / Orologgio (CloneFactory, blog Klon CA80, wątek „CA80 reaktywacja” na elektrodzie), tasza/bienata (Natasza Biecek), damik i pozostali uczestnicy wątku na elektroda.pl, użytkownicy microgeek.eu, Andrzej Lisek oraz autorzy repozytoriów technic0, Kris-Sekula, lskrzypczak, Roman-tor, kecajtop i stewor.
