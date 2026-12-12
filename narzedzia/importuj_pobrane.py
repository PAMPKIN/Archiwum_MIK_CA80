#!/usr/bin/env python3
"""Przenosi do archiwum pliki pobrane przeglądarką (nazwy ca80_<źródło>_<id>__<nazwa>).

Użycie (z katalogu głównego repozytorium):
    python3 narzedzia/importuj_pobrane.py              # szuka w folderze Pobrane/Downloads
    python3 narzedzia/importuj_pobrane.py ~/Pobrane    # albo we wskazanym folderze
    python3 narzedzia/importuj_pobrane.py --kopiuj     # kopiuje zamiast przenosić

Docelowe miejsce każdego pliku bierze z narzedzia/manifest.csv, a na końcu
odświeża SHA256SUMS. Pliki spoza manifestu zostawia w spokoju.
"""
import argparse
import csv
import hashlib
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
WZOR = re.compile(r"^ca80_(elektroda|microgeek)_(\d+)__")


def folder_pobranych():
    try:
        d = subprocess.check_output(["xdg-user-dir", "DOWNLOAD"], text=True).strip()
        if d and os.path.isdir(d):
            return d
    except (OSError, subprocess.CalledProcessError):
        pass
    for kandydat in ("~/Pobrane", "~/Downloads"):
        d = os.path.expanduser(kandydat)
        if os.path.isdir(d):
            return d
    sys.exit("Nie znalazłem folderu Pobrane – podaj go jako argument.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", nargs="?", help="folder z pobranymi plikami")
    ap.add_argument("--kopiuj", action="store_true", help="kopiuj zamiast przenosić")
    a = ap.parse_args()
    zrodlo = os.path.expanduser(a.folder) if a.folder else folder_pobranych()

    cele = {}
    with open(os.path.join(ROOT, "narzedzia", "manifest.csv"), encoding="utf8") as f:
        for w in csv.DictReader(f):
            m = re.search(r"id=(\d+)", w["url"])
            if m and w["zrodlo"] in ("elektroda", "microgeek"):
                cele[(w["zrodlo"], m.group(1))] = w["plik_docelowy"]

    przeniesione, pominiete, znalezione = 0, [], set()
    for nazwa in sorted(os.listdir(zrodlo)):
        m = WZOR.match(nazwa)
        if not m or nazwa.endswith((".crdownload", ".part")):
            continue
        klucz = (m.group(1), m.group(2))
        if klucz not in cele:
            pominiete.append(nazwa)
            continue
        if klucz in znalezione:  # duplikat typu "plik (1).pdf"
            continue
        znalezione.add(klucz)
        cel = os.path.join(ROOT, cele[klucz])
        os.makedirs(os.path.dirname(cel), exist_ok=True)
        (shutil.copy2 if a.kopiuj else shutil.move)(os.path.join(zrodlo, nazwa), cel)
        przeniesione += 1

    brak = sorted(k for k in cele if k not in znalezione and not os.path.exists(os.path.join(ROOT, cele[k])))
    print(f"Przeniesiono: {przeniesione} plików z {zrodlo}")
    if pominiete:
        print(f"Nierozpoznane (pominięte): {len(pominiete)}")
    if brak:
        print(f"Jeszcze brakuje w archiwum: {len(brak)} – " + ", ".join(f"{z}:{i}" for z, i in brak[:20]))

    sumy = []
    for kat in ("materialy", "dokumentacja", "rom"):
        for d, _, pliki in os.walk(os.path.join(ROOT, kat)):
            for p in pliki:
                sc = os.path.join(d, p)
                h = hashlib.sha256()
                with open(sc, "rb") as f:
                    for blok in iter(lambda: f.read(1 << 20), b""):
                        h.update(blok)
                sumy.append(f"{h.hexdigest()}  {os.path.relpath(sc, ROOT)}")
    with open(os.path.join(ROOT, "SHA256SUMS"), "w") as f:
        f.write("\n".join(sorted(sumy, key=lambda x: x.split("  ")[1])) + "\n")
    print(f"SHA256SUMS: {len(sumy)} plików")


if __name__ == "__main__":
    main()
