from pathlib import Path

folder = Path("data")
folder.mkdir(exist_ok=True)

berkas = folder / "mahasiswa.csv"
berkas.write_text(
    "nim,nama,ipk\n2401,Ani,3.75\n2402,Budi,3.40\n",
    encoding="utf-8")

print(berkas.name, berkas.suffix, berkas.exists())
print(berkas.read_text(encoding="utf-8"))
