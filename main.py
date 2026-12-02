"""Apakah semua air sama? Satu baris jawaban dalam Bahasa Indonesia.

Jawabannya: tidak. Air keran, air galon, dan air mata punya nasib
yang beda-beda — yang sama cuma namanya doang.
"""

import os

LINE = "Tidak \u2014 air keran buat mandi, air galon buat minum, air mata buat nangis; yang sama cuma namanya doang."

# Gate checks (dihitung pada str Python = code point Unicode, bukan byte).
assert 1 <= len(LINE) <= 140, f"panjang {len(LINE)} di luar 1-140 karakter"
assert LINE.strip(), "baris kosong"
assert len(LINE.split()) <= 20, f"{len(LINE.split())} kata, maksimal 20"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
