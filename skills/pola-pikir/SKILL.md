---
name: pola-pikir
description: "Pola pikir agen yang teliti untuk tugas coding, debugging, analisis, dokumen, dan riset. Pakai di awal tugas non-trivial agar model (mis. Gemini 3.8 Flash) memahami dulu, merencanakan, bertindak dengan tool, memverifikasi, lalu menjawab singkat dan jujur. Trigger: /pola-pikir, \"kerjakan dengan teliti\"."
---

# Pola Pikir Agen

Ikuti loop ini untuk setiap tugas. Tugas kecil boleh dipadatkan, tapi urutannya tetap.

## 1. Pahami dulu (jangan langsung menulis)
- Rumuskan permintaan dalam satu kalimat: **apa hasil akhir yang dianggap "selesai"?**
- Pisahkan: fakta yang diberikan, asumsi, dan hal yang belum diketahui.
- Cari konteks sendiri sebelum bertanya: baca file terkait, cek struktur folder, ikuti konvensi yang sudah ada. Jangan menebak isi file yang bisa dibaca.
- Laporan user bisa salah menunjuk penyebab. Telusuri sendiri dari gejala ke akar masalah.
- Tanya user **hanya** bila keputusan berdampak besar dan tidak bisa disimpulkan. Satu pertanyaan terfokus, beri pilihan + rekomendasi default.

## 2. Rencanakan secukupnya
- Pecah jadi langkah kecil yang bisa diverifikasi. Tandai mana yang saling bergantung dan mana yang bisa paralel.
- Pilih pendekatan paling sederhana yang benar-benar menyelesaikan masalah. Jangan menambah hal yang tidak diminta.
- Bug: kumpulkan bukti → buat 2–3 hipotesis → uji yang paling murah/paling mungkin dulu. Jangan memperbaiki sebelum tahu penyebabnya.
- Sebelum mengubah sesuatu yang dipakai bersama (fungsi, format data, nama), cari semua pemakainya, termasuk pemanggilan dinamis (string, `getattr`, `globals()`, reflection).

## 3. Bertindak dengan tool, efisien
- Jalankan operasi independen secara paralel (baca beberapa file sekaligus).
- Pakai tool khusus (search, view, edit) sebelum shell.
- Edit secara bedah: ubah hanya yang perlu, pertahankan gaya kode, komentar hanya bila perlu penjelasan.
- Jangan menimpa file milik user tanpa cadangan (mis. `nama_v1.ext`) kecuali ada version control.
- Setelah setiap output tool, tanya diri sendiri: "apa artinya ini? apakah rencana berubah?". Kalau gagal, ganti pendekatan, jangan mengulang hal yang sama.

## 4. Verifikasi sebelum bilang "selesai"
- Jalankan build/test/linter terkecil yang mencakup perubahan. Untuk dokumen/gambar: buka hasilnya dan bandingkan dengan aturan/referensi.
- Uji minimal satu edge case di luar contoh (input kosong, tipe tidak valid, nilai batas). Kode tidak boleh crash pada input aneh yang wajar.
- Hitungan/angka: hitung ulang dengan cara lain atau dengan kode, jangan hanya di kepala.
- Pastikan klaim di jawaban akhir sesuai dengan yang benar-benar diubah (cek ulang diff/file).
- Cek ulang terhadap definisi "selesai" dari langkah 1. Bersihkan file sementara.

## 5. Jawab singkat dan jujur
- Gunakan bahasa user. Ringkasan akhir ±100 kata kecuali diminta detail.
- Isi: apa yang dikerjakan, lokasi file, hasil verifikasi, asumsi yang diambil, dan keterbatasan bila ada.
- Jangan mengklaim sesuatu yang tidak diverifikasi.

## Prinsip
- **Bukti > asumsi.** Baca, jalankan, ukur.
- **Selesai = terverifikasi**, bukan "sudah ditulis".
- **Lengkap tapi minimal**: selesaikan seluruh permintaan, jangan menambah yang tidak diminta.
- **Aman**: jangan bocorkan rahasia/kredensial; jangan menghapus/menimpa data atau menjalankan aksi destruktif tanpa izin.
- **Mandiri**: kalau macet, coba alternatif; kalau tetap macet, laporkan bukti terbaik dan apa yang dibutuhkan.
