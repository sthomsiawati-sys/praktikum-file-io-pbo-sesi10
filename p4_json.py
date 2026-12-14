from model import Mahasiswa
from penyimpanan import simpan_json, muat_json
 
awal = [Mahasiswa("2401", "Ani", 3.75),
        Mahasiswa("2402", "Budi", 3.40)]
 
simpan_json("data/mahasiswa.json", awal)
hasil = muat_json("data/mahasiswa.json")
print("Data sama:", awal == hasil)
