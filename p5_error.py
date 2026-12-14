import json
from penyimpanan import muat_json


def muat_aman(path):
    try:
        return muat_json(path)
    except FileNotFoundError:
        print("Berkas belum ada:", path)
        return []
    except json.JSONDecodeError as err:
        print("JSON rusak di baris", err.lineno)
    except (TypeError, UnicodeDecodeError) as err:
        print("Data tidak sesuai:", err)
    except OSError as err:
        print("Kesalahan I/O:", err)
    return None


print(muat_aman("data/tidak_ada.json"))


with open("data/rusak.json", "w", encoding="utf-8") as f:
    f.write("[{")
print(muat_aman("data/rusak.json"))
