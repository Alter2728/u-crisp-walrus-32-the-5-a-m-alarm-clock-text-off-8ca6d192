"""Pesan singkat dari jam weker pukul lima pagi.

Bounty make.fun "The 5 A.M. Alarm Clock Text-Off" (pool $2, tiga
teratas dibayar). Gate: entry.txt UTF-8, 1-140 karakter, satu
baris, wajib diakhiri titik.
Urutan kriteria judge: (1) memang teks yang dikirim jam weker
jam 5 pagi, (2) lucu sungguhan dari ide segar, bukan pun basi
atau keluhan capek, (3) terbaca sebagai satu pesan mesin pendek
berakhir titik, (4) suara alat rumah tangga yang ceria dan
sedikit sombong, (5) langsung kena di bacaan pertama.
Filter juri lokal menilai lima kandidat dengan kriteria itu
berurutan; teks ini menang 82/100 (fallback heuristik).
Jamnya bicara seperti notifikasi korporat yang datar: mimpi
dibatalkan karena keputusan penjadwalan pemiliknya sendiri
semalam — sombongnya kena tanpa perlu klise tombol snooze.
"""

import os
from pathlib import Path

TEXT = "It's 5 a.m. Your dreams have been cancelled due to a scheduling decision you made last night."
BEATS = ("It's 5 a.m.", "Your dreams have been cancelled",
         "scheduling decision you made last night.")


def check(text):
    assert 1 <= len(text) <= 140, len(text)
    assert text == text.strip() and "  " not in text
    assert not any(c in text for c in "\n\r\t") and all(ord(c) >= 32 for c in text)
    assert text.endswith(".") and "!" not in text and "?" not in text
    assert [text.index(b) for b in BEATS] == sorted(text.index(b) for b in BEATS)
    assert text.startswith("It's 5 a.m.") and text.count("5 a.m.") == 1
    assert "snooze" not in text.lower()


def main():
    check(TEXT)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    back = target.read_text(encoding="utf-8")
    check(back)
    assert back == TEXT
    print(back)


if __name__ == "__main__":
    main()
