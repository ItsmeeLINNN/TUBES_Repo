# Analisis Kompleksitas Algoritma — Frekuensi Kategori Wisata

Tugas Besar Mata Kuliah **Analisis Kompleksitas Algoritma** (Semester Ganjil 2026/2027), Topik 117.

**Kelompok Codometric**

- Source code: https://github.com/ItsmeeLINNN/TUBES_Repo
- Demo (GitHub Pages): https://itsmeelinnn.github.io/TUBES_Repo/

| Anggota | NIM |
|---|---|
| Fadhlin Nauri Mahrijar | 2211102339 |
| Naufal Hanif Saputra | 109082500209 |
| Mahardhika Putra Azlian | 109082500025 |

## Deskripsi

Menghitung frekuensi kemunculan kategori wisata (`pantai`, `gunung`, `budaya`, `kuliner`, `belanja`) pada kolom `Description` dari [Indonesia Tourism Destination Dataset](https://www.kaggle.com/datasets/aprabowo/indonesia-tourism-destination). Studi kasus ini membandingkan dua algoritma untuk masalah yang sama:

- **Iteratif** — memindai setiap deskripsi dengan perulangan.
- **Rekursif** — *divide-and-conquer*: bagi kumpulan deskripsi, hitung tiap bagian, gabungkan hasilnya.

Kedua algoritma berada pada kelas **O(N·K·L) ≈ O(N)**. Iteratif lebih tepat digunakan karena ruangnya O(K) dan tidak memiliki overhead pemanggilan fungsi; rekursif memakai O(K log N) serta `2N−1` pemanggilan.

## Isi repository

| File | Keterangan |
|---|---|
| `index.html` | Aplikasi web mandiri (buka langsung di browser / GitHub Pages) |
| `dataset.js` | 437 deskripsi asli dari dataset Kaggle, dipakai oleh `index.html` |
| `benchmark.py` | Skrip benchmark Python + grafik (`matplotlib`) |
| `aka_tugas_besar_colab.ipynb` | Notebook Google Colab berisi kode dan hasil eksekusi |
| `benchmark_results.csv` | Tabel hasil pengukuran (11 ukuran input) |
| `benchmark_chart.png` | Grafik perbandingan *running time* |
| `laporan.md` | Laporan lengkap 7 bagian |
| `sync_colab_results.py` | Sinkronisasi angka benchmark ke hasil Colab |

## Cara menjalankan

### Aplikasi web
Buka `index.html` di browser, atau aktifkan **GitHub Pages** (Settings → Pages → Deploy from branch `main` / root) lalu kunjungi `https://itsmeelinnn.github.io/TUBES_Repo/`.

Fitur aplikasi:
1. Antar muka utama
2. Pilih algoritma: Iteratif / Rekursif / Keduanya
3. Tentukan ukuran input (1–10000)
4. Tabel perbandingan *running time*
5. Visualisasi grafik *running time*

### Benchmark Python
```bash
pip install matplotlib
python benchmark.py
python benchmark.py path/ke/tourism_with_id.csv   # opsional, pakai CSV asli
```
Menghasilkan `benchmark_results.csv` dan `benchmark_chart.png`.

### Google Colab
Buka notebook `aka_tugas_besar_colab.ipynb` di [Colab](https://colab.research.google.com/), lalu **Runtime → Run all**. Dataset diunduh otomatis dari Kaggle.

## Hasil

Frekuensi pada 437 deskripsi:

| Kategori | Frekuensi |
|---|---:|
| pantai | 346 |
| gunung | 169 |
| budaya | 81 |
| kuliner | 33 |
| belanja | 16 |

Pengukuran dengan 7 pengulangan pada Google Colab:

| N | Iteratif (ms) | Rekursif (ms) | Rasio |
|---:|---:|---:|---:|
| 1 | 1.918 | 1.327 | 0.69 |
| 10 | 7.839 | 4.302 | 0.55 |
| 100 | 72.999 | 77.206 | 1.06 |
| 1000 | 1070.013 | 779.113 | 0.73 |
| 10000 | 9174.054 | 9249.299 | 1.01 |

Rasio berfluktuasi di sekitar 1, sehingga kedua algoritma memiliki kelas kompleksitas yang sama. Selisihnya berada dalam batas *noise* pengukuran.

Catatan: dataset asli hanya memuat 437 deskripsi. Untuk ukuran input di atas itu, deskripsi diulang secara siklis.

## Referensi

- Aprabowo. *Indonesia Tourism Destination Dataset*. Kaggle. https://www.kaggle.com/datasets/aprabowo/indonesia-tourism-destination
- Cormen, T. H., dkk. *Introduction to Algorithms* (3rd ed.). MIT Press, 2013.
- Munir, R. *Matematika Diskrit*. Informatika Bandung, 2011.
