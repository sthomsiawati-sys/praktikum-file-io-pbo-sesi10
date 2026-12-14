import json
from dataclasses import asdict
from pathlib import Path
from model import Mahasiswa
 
def simpan_json(path, daftar):
    data = [asdict(m) for m in daftar]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
 
def muat_json(path):
    with open(path, encoding="utf-8") as f:
        return [Mahasiswa(**d) for d in json.load(f)]
