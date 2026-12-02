from pembayaran import proses, proses_tunai

def checkout(keranjang, metode):
    total = sum(keranjang)
    return proses(metode, total)

def bayar_cepat(jumlah):
    return proses_tunai(jumlah)

if __name__ == "__main__":
    print(checkout([10000, 5000], "tunai"))
    print(checkout([20000], "transfer"))
    print(bayar_cepat(7000))
