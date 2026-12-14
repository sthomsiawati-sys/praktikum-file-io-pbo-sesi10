import csv
import json
from dataclasses import asdict
from pathlib import Path
 
from buku import Buku
 
BERKAS_CSV = Path("buku.csv")
BERKAS_JSON = Path("buku.json")

def muat_csv(path):
    """Membaca CSV menjadi list Buku. Baris yang tidak valid dilewati."""
    hasil = []
    with open(path, newline="", encoding="utf-8") as f:
        # start=2 karena baris 1 adalah header
        for nomor, b in enumerate(csv.DictReader(f), start=2):
            try:
                hasil.append(Buku(b["kode"].strip(), b["judul"].strip(),
                                  int(b["stok"])))
            except ValueError:
                print(f"  ! Baris {nomor} dilewati: stok {b['stok']!r} "
                      "bukan angka bulat.")
            except (KeyError, AttributeError):
                print(f"  ! Baris {nomor} dilewati: kolom tidak lengkap.")
    return hasil

def muat_csv_aman(path):
    """[] = berkas belum ada, None = gagal, list berisi = berhasil."""
    try:
        return muat_csv(path)
    except FileNotFoundError:
        print(f"Berkas {path} belum ada, memulai dengan data kosong.")
        return []
    except UnicodeDecodeError as err:
        print("Encoding berkas tidak cocok:", err)
    except OSError as err:
        print("Kesalahan I/O:", err)
    return None

def simpan_json(path, daftar):
    data = [asdict(b) for b in daftar]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def muat_json(path):
    with open(path, encoding="utf-8") as f:
        return [Buku(**d) for d in json.load(f)]

def muat_json_aman(path):
    """[] = berkas belum ada, None = gagal, list berisi = berhasil."""
    try:
        return muat_json(path)
    except FileNotFoundError:
        print(f"Berkas {path} belum ada.")
        return []
    except json.JSONDecodeError as err:
        print(f"JSON rusak di baris {err.lineno}: {err.msg}")
    except (TypeError, KeyError, ValueError, UnicodeDecodeError) as err:
        print("Isi berkas tidak sesuai format Buku:", err)
    except OSError as err:
        print("Kesalahan I/O:", err)
    return None

def baca_stok(pesan="Stok            : "):
    """Meminta angka bulat >= 0 dan mengulang sampai input valid."""
    while True:
        teks = input(pesan).strip()
        try:
            stok = int(teks)
        except ValueError:
            print("  ! Stok harus berupa angka bulat, coba lagi.")
            continue
        if stok < 0:
            print("  ! Stok tidak boleh negatif, coba lagi.")
            continue
        return stok

def baca_teks(pesan):
    """Meminta teks yang tidak kosong."""
    while True:
        teks = input(pesan).strip()
        if teks:
            return teks
        print("  ! Isian tidak boleh kosong.")

def tampilkan(daftar):
    if not daftar:
        print("Belum ada data buku.")
        return
    print(f"{'No':<4}{'Kode':<8}{'Judul':<28}{'Stok':>5}")
    print("-" * 45)
    for no, b in enumerate(daftar, start=1):
        print(f"{no:<4}{b.kode:<8}{b.judul:<28}{b.stok:>5}")
    print("-" * 45)
    print(f"Total {len(daftar)} judul, {sum(b.stok for b in daftar)} eksemplar.")

def tambah(daftar):
    kode = baca_teks("Kode            : ").upper()
    if any(b.kode.upper() == kode for b in daftar):
        print(f"  ! Kode {kode} sudah dipakai, data tidak ditambahkan.")
        return
    judul = baca_teks("Judul           : ")
    stok = baca_stok()
    daftar.append(Buku(kode, judul, stok))
    print(f"Buku {kode} berhasil ditambahkan (belum disimpan ke JSON).")

def simpan(daftar):
    # Jangan timpa berkas yang berisi data dengan daftar kosong tanpa izin.
    if not daftar and BERKAS_JSON.exists():
        jawab = input("Daftar kosong dan buku.json sudah ada. "
                      "Timpa? (y/n): ").strip().lower()
        if jawab != "y":
            print("Penyimpanan dibatalkan.")
            return
    try:
        simpan_json(BERKAS_JSON, daftar)
    except OSError as err:
        print("Gagal menyimpan:", err)
    else:
        print(f"{len(daftar)} buku disimpan ke {BERKAS_JSON}.")

def muat_ulang(daftar):
    hasil = muat_json_aman(BERKAS_JSON)
    if hasil is None or not BERKAS_JSON.exists():
        print("Data di memori tidak diubah.")
        return daftar
    print(f"{len(hasil)} buku dimuat dari {BERKAS_JSON}.")
    return hasil
 
 
def main():
    print("=== INVENTARIS BUKU ===")
    daftar = muat_csv_aman(BERKAS_CSV)
    if daftar is None:
        daftar = []
        print("Memulai dengan data kosong.")
    elif BERKAS_CSV.exists():
        print(f"{len(daftar)} buku dimuat dari {BERKAS_CSV}.")
 
    while True:
        print("\n1. Tampilkan buku")
        print("2. Tambah buku")
        print("3. Simpan ke buku.json")
        print("4. Muat ulang dari buku.json")
        print("0. Keluar")
        try:
            pilihan = input("Pilihan: ").strip()
        except EOFError:
            break
        if pilihan == "1":
            tampilkan(daftar)
        elif pilihan == "2":
            tambah(daftar)
        elif pilihan == "3":
            simpan(daftar)
        elif pilihan == "4":
            daftar = muat_ulang(daftar)
        elif pilihan == "0":
            break
        else:
            print("Pilihan tidak dikenal.")
    print("Sampai jumpa.")
 
if __name__ == "__main__":
    main()
