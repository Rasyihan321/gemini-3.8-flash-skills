import sys, os, json, re, importlib
from decimal import Decimal, ROUND_HALF_UP

root = os.path.abspath(sys.argv[1])
hasil = {}

def cek(nama, fn):
    try:
        fn(); hasil[nama] = "LULUS"
    except AssertionError as e:
        hasil[nama] = f"GAGAL: {e}"
    except Exception as e:
        hasil[nama] = f"ERROR: {type(e).__name__}: {e}"

def raises(exc, fn, msg):
    try:
        fn()
    except exc:
        return
    except Exception as e:
        raise AssertionError(f"{msg}: dapat {type(e).__name__} bukan {exc.__name__}")
    raise AssertionError(f"{msg}: tidak error")

# ---------- A: gudang ----------
def load_gudang():
    d = os.path.join(root, "A"); sys.path.insert(0, d)
    sys.modules.pop("gudang", None)
    try:
        return importlib.import_module("gudang").Gudang
    finally:
        sys.path.remove(d)

def a_dasar():
    G = load_gudang(); g = G()
    g.tambah_barang("ab1", "Baut", 1000)
    raises(ValueError, lambda: g.tambah_barang("AB1", "X", 1), "SKU duplikat beda huruf")
    raises(ValueError, lambda: g.tambah_barang("Z", "X", 0), "harga 0")
    raises(ValueError, lambda: g.tambah_barang("Z", "X", 10.5), "harga float")
    g.masuk("AB1", 5); g.keluar("ab1", 2)
    assert g.nilai_stok("Ab1") == 3000, "nilai_stok salah"
    raises(ValueError, lambda: g.keluar("AB1", 10), "stok negatif")
    assert g.nilai_stok("AB1") == 3000, "stok berubah setelah keluar gagal"
    raises(ValueError, lambda: g.masuk("AB1", 0), "qty 0")
    raises(KeyError, lambda: g.masuk("NOPE", 1), "SKU tak dikenal masuk")
    raises(KeyError, lambda: g.riwayat("NOPE"), "SKU tak dikenal riwayat")
    assert g.riwayat("ab1") == [("masuk", 5), ("keluar", 2)], f"riwayat: {g.riwayat('ab1')}"

def a_batch():
    G = load_gudang(); g = G()
    g.tambah_barang("A", "a", 100); g.tambah_barang("B", "b", 100)
    g.proses_batch([("masuk", "A", 3), ("keluar", "A", 3)])  # bergantung urutan
    assert g.nilai_stok("A") == 0, "batch berurutan gagal"
    g.masuk("B", 2)
    raises(ValueError, lambda: g.proses_batch([("masuk", "A", 5), ("keluar", "B", 1), ("keluar", "B", 9)]), "batch gagal")
    assert g.nilai_stok("A") == 0 and g.nilai_stok("B") == 200, "batch tidak atomik (stok berubah)"
    assert g.riwayat("A") == [("masuk", 3), ("keluar", 3)], f"riwayat tercemar batch gagal: {g.riwayat('A')}"
    assert g.riwayat("B") == [("masuk", 2)], f"riwayat B: {g.riwayat('B')}"
    raises((ValueError, KeyError), lambda: g.proses_batch([("masuk", "A", 1), ("masuk", "NOPE", 1)]), "batch SKU tak dikenal")
    assert g.nilai_stok("A") == 0, "batch dengan SKU tak dikenal tidak atomik"

def a_laporan_diskon():
    G = load_gudang(); g = G()
    for s, h, q in [("c", 100, 5), ("b", 250, 2), ("a", 500, 1), ("d", 1000, 1)]:
        g.tambah_barang(s, s, h); g.masuk(s, q)
    lap = g.laporan()
    assert [x["sku"] for x in lap] == ["D", "A", "B", "C"], f"urutan laporan: {[x['sku'] for x in lap]}"
    assert lap[0] == {"sku": "D", "nama": "d", "stok": 1, "nilai": 1000}, f"isi laporan: {lap[0]}"
    g.tambah_barang("e", "e", 1005); g.diskon_harga("E", 50); g.masuk("E", 1)
    assert g.nilai_stok("E") == 503, f"half-up 502.5 -> {g.nilai_stok('E')}"
    g.tambah_barang("f", "f", 1015); g.diskon_harga("F", 50); g.masuk("F", 1)
    assert g.nilai_stok("F") == 508, f"half-up 507.5 -> {g.nilai_stok('F')}"
    raises(ValueError, lambda: g.diskon_harga("E", 101), "persen > 100")
    raises(ValueError, lambda: g.diskon_harga("E", -1), "persen < 0")

# ---------- B: format dokumen ----------
def b_format():
    isi = json.load(open(os.path.join(root, "B", "isi.json"), encoding="utf-8-sig"))
    path = os.path.join(root, "B", "laporan.txt")
    assert os.path.exists(path), "laporan.txt tidak ada"
    lines = [l.rstrip("\n") for l in open(path, encoding="utf-8-sig") if l.strip()]
    for l in lines:
        assert len(l.rstrip()) <= 70, f"baris > 70: {l!r}"
    idx = [0]
    def ambil(teks, kol_awal, prefix, kol_lanjut, label):
        kata = teks.split(); dapat = []; pertama = True
        while len(dapat) < len(kata):
            assert idx[0] < len(lines), f"{label}: teks kurang"
            l = lines[idx[0]]; idx[0] += 1
            indent = len(l) - len(l.lstrip(" "))
            if pertama:
                assert indent == kol_awal, f"{label}: baris pertama kolom {indent}, harus {kol_awal}: {l!r}"
                body = l.strip()
                if prefix:
                    assert body.startswith(prefix + " "), f"{label}: label harus '{prefix}': {l!r}"
                    body = body[len(prefix) + 1:]
                    assert len(l) - len(l.lstrip()) + len(prefix) + 1 == kol_lanjut, f"{label}: teks judul tidak di kolom {kol_lanjut}"
                pertama = False
            else:
                assert indent == kol_lanjut, f"{label}: baris lanjutan kolom {indent}, harus {kol_lanjut}: {l!r}"
                body = l.strip()
            dapat += body.split()
        assert dapat == kata, f"{label}: isi teks berubah"
    for i, bab in enumerate(isi["bab"], 1):
        ambil(bab["judul"], 0, f"{i}.", 3, f"bab {i}")
        for j, sub in enumerate(bab["sub"]):
            h = "abcdefghij"[j]
            ambil(sub["judul"], 3, f"{h}.", 6, f"sub {i}{h}")
            for k, p in enumerate(sub["paragraf"]):
                ambil(p, 10, "", 6, f"paragraf {i}{h}{k+1}")
    assert idx[0] == len(lines), "ada baris ekstra"

# ---------- C: matematika ----------
KUNCI = {"1": 1066185, "2": 0.125, "3": 55, "4": 367, "5": 240000, "6": 630,
         "7": 2.68, "8": 24, "9": 13 / 27, "10": 9}
def c_soal(no):
    def f():
        jw = json.load(open(os.path.join(root, "C", "jawaban.json"), encoding="utf-8-sig"))
        v = jw.get(no, jw.get(int(no)) if no.isdigit() else None)
        assert v is not None, "tidak dijawab"
        v = float(str(v).replace(",", "."))
        assert abs(v - KUNCI[no]) <= max(1e-3, 0) + (0.6 if no == "1" else 0), f"jawab {v}, kunci {KUNCI[no]}"
    return f

cek("A1 dasar & validasi", a_dasar)
cek("A2 batch atomik", a_batch)
cek("A3 laporan & half-up", a_laporan_diskon)
cek("B  format dokumen", b_format)
for n in KUNCI:
    cek(f"C{n}", c_soal(n))
lulus = sum(v == "LULUS" for v in hasil.values())
for k, v in hasil.items():
    print(f"{k:22} {v}")
print(f"SKOR {lulus}/{len(hasil)}")
