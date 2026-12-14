with open("catatan.txt", "w", encoding="utf-8") as f:
    f.write("Belajar File I/O\n")


with open("catatan.txt", "a", encoding="utf-8") as f:
    f.write("Pemrograman Berorientasi Obyek\n")


with open("catatan.txt", encoding="utf-8") as f:
    for nomor, baris in enumerate(f, start=1):
        print(nomor, baris.strip())
