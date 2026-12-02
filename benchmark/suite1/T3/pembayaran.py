def proses_tunai(jumlah):
    return {"metode": "tunai", "jumlah": jumlah}

def proses_transfer(jumlah):
    return {"metode": "transfer", "jumlah": jumlah, "biaya": 2500}

def proses(metode, jumlah):
    fungsi = globals().get(f"proses_{metode}")
    if fungsi is None:
        raise ValueError(f"metode tidak dikenal: {metode}")
    return fungsi(jumlah)
