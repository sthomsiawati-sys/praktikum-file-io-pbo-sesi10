# Praktikum File I/O dan Serialisasi Data

## Tujuan

- Membaca dan menulis berkas teks dengan `open()` dan `pathlib`.
- Mengubah data CSV dan JSON menjadi objek.
- Menyimpan objek ke JSON.
- Menangani `FileNotFoundError` dan kesalahan I/O lainnya.

## Struktur Proyek

```
praktikum-file-io/
├── p1_teks.py          # Percobaan 1: berkas teks dengan open()
├── p2_path.py          # Percobaan 2: pathlib
├── model.py            # kelas Mahasiswa (dataclass)
├── p3_csv.py           # Percobaan 3: CSV menjadi objek
├── penyimpanan.py      # simpan_json() dan muat_json()
├── p4_json.py          # Percobaan 4: objek ke JSON
├── p5_error.py         # Percobaan 5: penanganan kesalahan I/O
├── buku.py             # Tugas mandiri: dataclass Buku
├── inventaris.py       # Tugas mandiri: aplikasi menu inventaris
├── buku.csv            # Tugas mandiri: data awal buku
├── buku.json           # Tugas mandiri: dibuat oleh program (menu 3)
├── catatan.txt         # dibuat oleh p1_teks.py
└── data/
    ├── mahasiswa.csv   # dibuat oleh p2_path.py
    ├── mahasiswa.json  # dibuat oleh p4_json.py
    └── rusak.json      # dibuat oleh p5_error.py
```

## Cara Menjalankan

Jalankan semua perintah dari folder proyek.

```bash
python p1_teks.py
python p2_path.py      # jalankan sebelum p3, karena membuat data/mahasiswa.csv
python p3_csv.py
python p4_json.py
python p5_error.py
python inventaris.py   # tugas mandiri
```

## Ringkasan Percobaan

| Percobaan                      | Berkas                         | Hasil yang diharapkan                                                           |
| ------------------------------ | ------------------------------ | ------------------------------------------------------------------------------- |
| 1. Berkas teks dengan `open()` | `p1_teks.py`                   | Dua baris bernomor: `1 Belajar File I/O` dan `2 Pemrograman Berorientasi Obyek` |
| 2. `pathlib`                   | `p2_path.py`                   | `mahasiswa.csv .csv True`, diikuti isi berkas                                   |
| 3. CSV menjadi objek           | `model.py`, `p3_csv.py`        | Dua objek `Mahasiswa` dengan `ipk` bertipe float                                |
| 4. Objek ke JSON               | `penyimpanan.py`, `p4_json.py` | `Data sama: True`                                                               |
| 5. Menangani kesalahan I/O     | `p5_error.py`                  | Pesan berkas hilang dan `[]`, lalu pesan JSON rusak di baris 1 dan `None`       |

Catatan: nilai `[]` berarti belum ada data, sedangkan `None` berarti pemuatan gagal sehingga berkas lama tidak boleh ditimpa.

## Tugas Mandiri: Inventaris Buku

Aplikasi inventaris buku berbasis menu dengan ketentuan:

- Dataclass `Buku` berisi `kode`, `judul`, dan `stok` (int).
- Memuat data awal dari `buku.csv`.
- Menu tampilkan, tambah, dan simpan ke `buku.json`.
- Menangani berkas hilang, JSON rusak, dan input stok yang bukan angka.

Menu pada aplikasi:

```
1. Tampilkan buku
2. Tambah buku
3. Simpan ke buku.json
4. Muat ulang dari buku.json
0. Keluar
```

Alur data: `buku.csv` → objek `Buku` → `buku.json` → objek `Buku`.

## Kendala Umum

| Pesan atau gejala            | Solusi                                                               |
| ---------------------------- | -------------------------------------------------------------------- |
| `FileNotFoundError` pada p3  | Jalankan p2 lebih dulu dan pastikan terminal berada di folder proyek |
| `ModuleNotFoundError: model` | Pastikan `model.py` satu folder dengan program                       |
| `IndentationError`           | Gunakan indentasi 4 spasi secara konsisten                           |

## Menyimpan ke Git

```bash
git add .
git commit -m "Praktikum File I/O dan serialisasi"
git branch -M main
git remote add origin https://github.com/USERNAME/praktikum-file-io.git
git push -u origin main
```

```bash
git config --global user.name "Nama Anda"
git config --global user.email "email@anda"
```
