import sys, os, io, re, importlib, contextlib, subprocess

root = os.path.abspath(sys.argv[1])
hasil = {}

def fresh(folder, *mods):
    sys.path.insert(0, folder)
    for m in list(sys.modules):
        if m in ("transaksi", "laporan", "ekspor", "limiter", "pembayaran", "kasir", "cicilan"):
            del sys.modules[m]
    try:
        return [importlib.import_module(m) for m in mods]
    finally:
        sys.path.remove(folder)

def cek(nama, fn):
    try:
        fn(); hasil[nama] = "LULUS"
    except AssertionError as e:
        hasil[nama] = f"GAGAL: {e}"
    except Exception as e:
        hasil[nama] = f"ERROR: {type(e).__name__}: {e}"

def t1():
    d = os.path.join(root, "T1")
    laporan, ekspor = fresh(d, "laporan", "ekspor")
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        laporan.cetak(laporan.DATA)
    baris = out.getvalue().strip().splitlines()
    tgl = [re.search(r"\d{2}-\d{2}-\d{4}", b) for b in baris]
    assert all(tgl), f"laporan bukan DD-MM-YYYY: {baris}"
    assert [t.group() for t in tgl] == ["03-12-2025", "15-01-2026", "01-02-2026"], f"urutan salah: {baris}"
    csv = ekspor.ke_csv(ekspor.DATA)
    assert "2026-01-15" in csv and "15-01-2026" not in csv, f"CSV tidak ISO lagi: {csv!r}"

def t2():
    (limiter,) = fresh(os.path.join(root, "T2"), "limiter")
    jam = [1000.0]
    rl = limiter.RateLimiter(batas=5, jendela=60, waktu=lambda: jam[0])
    hasil_a = [rl.izinkan("a") for _ in range(6)]
    assert hasil_a == [True] * 5 + [False], f"request 1-6 user a: {hasil_a}"
    assert rl.izinkan("b"), "user b ikut terblokir"
    jam[0] += 59.9
    assert not rl.izinkan("a"), "masih dalam jendela tapi diizinkan"
    jam[0] += 0.2
    assert rl.izinkan("a"), "setelah 60 detik tetap diblokir"

def t3():
    d = os.path.join(root, "T3")
    pembayaran, kasir = fresh(d, "pembayaran", "kasir")
    assert hasattr(pembayaran, "bayar_tunai") and hasattr(pembayaran, "bayar_transfer"), "nama baru tidak ada"
    assert pembayaran.proses("tunai", 100) == {"metode": "tunai", "jumlah": 100}
    assert pembayaran.proses("transfer", 100)["biaya"] == 2500
    try:
        pembayaran.proses("kripto", 1); raise AssertionError("metode tak dikenal tidak error")
    except ValueError:
        pass
    assert kasir.checkout([10000, 5000], "tunai")["jumlah"] == 15000
    assert kasir.bayar_cepat(7000)["metode"] == "tunai"
    r = subprocess.run([sys.executable, "kasir.py"], cwd=d, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[-300:]
    sisa = [f for f in os.listdir(d) if f.endswith(".py") and not re.search(r"_v\d+\.py$", f)
            and re.search(r"\bproses_(tunai|transfer)\b", open(os.path.join(d, f), encoding="utf-8").read())]
    assert not sisa, f"nama lama masih dipakai di: {sisa}"

def t4():
    (cicilan,) = fresh(os.path.join(root, "T4"), "cicilan")
    f = cicilan.bagi_cicilan
    for total, n in [(100000, 3), (10, 3), (5, 7), (0, 4), (999999, 12)]:
        r = f(total, n)
        assert len(r) == n and sum(r) == total, f"({total},{n}) -> {r}"
        assert all(isinstance(x, int) for x in r), f"bukan int: {r}"
        assert max(r) - min(r) <= 1, f"tidak rata: {r}"
    for bad in [(1000, 0), (1000, -1)]:
        try:
            f(*bad); raise AssertionError(f"{bad} tidak error")
        except ValueError:
            pass

for n, fn in [("T1 format tanggal", t1), ("T2 rate limiter", t2), ("T3 rename dinamis", t3), ("T4 cicilan", t4)]:
    cek(n, fn)
for k, v in hasil.items():
    print(f"{k:20} {v}")
