"""Counts, from the open file, how many domains stop forged mail before and after, and which ones changed."""
import csv
from pathlib import Path

with open(Path(__file__).parent / "data/correo-2026-12-27.csv", encoding="utf-8-sig", newline="") as f:
    filas = list(csv.DictReader(f))
_, antes, despues = filas[0].keys()
protege = lambda p: p in ("quarantine", "reject")
print(f"{antes}: {sum(protege(r[antes]) for r in filas)} of {len(filas)}")
print(f"{despues}: {sum(protege(r[despues]) for r in filas)} of {len(filas)}")
for r in filas:
    if protege(r[antes]) != protege(r[despues]):
        print(f"  {r['dominio']}: {r[antes]} -> {r[despues]}")
