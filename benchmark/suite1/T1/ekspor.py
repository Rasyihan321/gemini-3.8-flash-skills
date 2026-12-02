import csv, io
from transaksi import DATA

def ke_csv(data):
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["id", "tanggal", "jumlah"])
    for t in data:
        w.writerow([t["id"], t["tanggal"], t["jumlah"]])
    return buf.getvalue()

if __name__ == "__main__":
    print(ke_csv(DATA))
