from datetime import date

def buat_transaksi(id, tgl, jumlah):
    return {"id": id, "tanggal": tgl.isoformat(), "jumlah": jumlah}

DATA = [
    buat_transaksi(1, date(2026, 1, 15), 50000),
    buat_transaksi(2, date(2025, 12, 3), 75000),
    buat_transaksi(3, date(2026, 2, 1), 20000),
]
