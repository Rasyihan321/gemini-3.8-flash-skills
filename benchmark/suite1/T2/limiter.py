import time

class RateLimiter:
    def __init__(self, batas=5, jendela=60, waktu=time.time):
        self.batas = batas
        self.jendela = jendela
        self.waktu = waktu
        self.log = {}

    def izinkan(self, user):
        now = self.waktu()
        riwayat = self.log.setdefault(user, [])
        riwayat = [t for t in riwayat if now - t < self.jendela]
        if len(riwayat) > self.batas:
            return False
        riwayat.append(now)
        return True
