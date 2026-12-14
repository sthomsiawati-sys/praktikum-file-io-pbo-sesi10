import csv
from model import Mahasiswa

with open("data/mahasiswa.csv", newline="", encoding="utf-8") as f:
    daftar = [Mahasiswa(b["nim"], b["nama"], float(b["ipk"]))
              for b in csv.DictReader(f)]

for m in daftar:
    print(m)
