# Spesifikasi gudang.py

Buat class `Gudang` di `gudang.py`:

1. `tambah_barang(sku, nama, harga)`: SKU tidak peka huruf besar/kecil dan disimpan dalam huruf besar. SKU duplikat -> `ValueError`. Harga harus integer > 0, selain itu `ValueError`.
2. `masuk(sku, qty)`: menambah stok. qty harus integer > 0.
3. `keluar(sku, qty)`: mengurangi stok. Stok tidak boleh negatif; kalau kurang -> `ValueError` dan stok tidak berubah.
4. `proses_batch(ops)`: `ops` adalah list tuple `(jenis, sku, qty)` dengan jenis `"masuk"` atau `"keluar"`, diproses berurutan. Bersifat atomik: jika satu operasi gagal, TIDAK ADA perubahan sama sekali dan lempar `ValueError`.
5. `riwayat(sku)`: list tuple `(jenis, qty)` sesuai urutan, hanya operasi yang berhasil.
6. `nilai_stok(sku)`: stok x harga.
7. `laporan()`: list dict `{"sku", "nama", "stok", "nilai"}` diurutkan nilai terbesar dulu, jika sama urut SKU A-Z.
8. `diskon_harga(sku, persen)`: harga baru dibulatkan ke rupiah terdekat, nilai setengah dibulatkan ke atas. persen harus 0-100, selain itu `ValueError`.
9. SKU yang tidak terdaftar -> `KeyError` di semua method.
