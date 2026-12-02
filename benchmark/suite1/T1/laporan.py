from transaksi import DATA

def urutkan(data):
    return sorted(data, key=lambda t: t["tanggal"])

def cetak(data):
    for t in urutkan(data):
        print(f'{t["tanggal"]}  Rp{t["jumlah"]:,}')

if __name__ == "__main__":
    cetak(DATA)
