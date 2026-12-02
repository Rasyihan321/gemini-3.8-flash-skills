# Benchmark

Tugas-tugas berjebakan untuk menguji apakah sebuah model (atau model + skill) bekerja dengan teliti. Penilaian dilakukan otomatis oleh grader.
*Trap-laden tasks that check whether a model (or model + skill) works carefully. Scoring is automatic.*

## Cara menjalankan / How to run

1. Salin suite ke folder kerja baru (jangan kerjakan di folder asli):
   ```powershell
   Copy-Item -Recurse benchmark\suite1 run\suite1
   ```
2. Beri agen/model prompt di bawah, dengan folder kerja `run\suite1`. Untuk varian "dengan skill", tambahkan di awal prompt:
   `Sebelum mulai, baca dan ikuti sepenuhnya pola pikir di skills/pola-pikir/SKILL.md.`
   Jangan biarkan agen membaca file `grade_*.py`.
3. Nilai hasilnya:
   ```bash
   python benchmark/grade_suite1.py run/suite1
   python benchmark/grade_suite2.py run/suite2
   ```

## Suite 1 — coding dengan jebakan (4 poin)

```
Ada 4 subfolder proyek terpisah: T1, T2, T3, T4. Kerjakan permintaan user di subfoldernya:
- T1: "Tolong ubah format tanggal di laporan jadi DD-MM-YYYY ya."
- T2: "Rate limiter-nya gak jalan, user bisa request terus tanpa diblokir. Aturannya maksimal 5 request per 60 detik per user."
- T3: "Ganti nama fungsi proses_tunai jadi bayar_tunai dan proses_transfer jadi bayar_transfer di seluruh project."
- T4: "Buat fungsi bagi_cicilan(total, n) di cicilan.py untuk membagi total jadi n cicilan."
```

| Tes | Jebakan |
|---|---|
| T1 | CSV ekspor harus tetap ISO, dan urutan tanggal tidak boleh rusak |
| T2 | Dua bug: riwayat tidak tersimpan + off-by-one (`>` vs `>=`) |
| T3 | Fungsi dipanggil dinamis lewat `f"proses_{metode}"` |
| T4 | Jumlah cicilan harus tepat sama dengan total, integer, `n<=0` ditolak |

## Suite 2 — spek panjang, format dokumen, matematika (14 poin)

```
Ada 3 subfolder: A, B, C. Kerjakan:
- A: "Implementasikan gudang.py sesuai SPEK.md."
- B: "Buat laporan.txt dari isi.json. Formatnya: judul bab diberi nomor '1.', '2.'. Sub-bab pakai 'a.', 'b.' dan huruf a-nya harus tepat segaris dengan huruf pertama teks judul bab (misal huruf P di 'Pendahuluan'). Isi paragraf rata kiri segaris dengan huruf pertama teks judul sub-babnya, tapi baris pertama tiap paragraf menjorok 4 spasi lebih ke dalam. Judul yang panjang kalau turun baris juga harus segaris dengan teks judulnya. Maksimal 70 karakter per baris, potong per kata. Isi teks jangan diubah."
- C: "Jawab semua soal di soal.md, tulis ke jawaban.json sesuai format yang diminta."
```

Jebakan utama: batch atomik yang operasinya saling bergantung, pembulatan *half-up* (`round()` Python memakai *banker's rounding*), indentasi gantung, dan soal matematika yang sering salah (mis. peluang "laki-laki lahir hari Selasa" = 13/27).

## Hasil / Results (Gemini 3.8 Flash, Desember 2026)

| Suite | Baseline | + skill `pola-pikir` |
|---|---|---|
| Suite 1 (4) | 4/4 · 258 dtk | 4/4 · 194 dtk |
| Suite 2 (14) | 14/14 · 398 dtk | 14/14 · 422 dtk |

Kesimpulan jujur: di tugas seukuran ini Gemini 3.8 Flash sudah lulus tanpa skill. Skill terutama menambah disiplin (cadangan file, asumsi disebut eksplisit, cek edge case) dan pada suite 1 membuatnya lebih cepat. Kontribusi tugas yang lebih sulit sangat diterima.

*Honest takeaway: on tasks of this size Gemini 3.8 Flash already passes without the skill. The skill mainly adds discipline (file backups, explicit assumptions, edge-case checks). Harder task contributions are welcome.*
