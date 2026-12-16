# Analisis Kompleksitas Algoritma Iteratif dan Rekursif untuk Menghitung Frekuensi Kategori Wisata pada *Indonesia Tourism Destination Dataset*

**Mata kuliah:** Analisis Kompleksitas Algoritma — Semester Ganjil 2026/2027  
**Topik:** 117 — Frekuensi Kategori Wisata  
**Kelompok:** Codometric

---

## 1. Judul Laporan

**Analisis Kompleksitas Algoritma Iteratif dan Rekursif untuk Menghitung Frekuensi Kategori Wisata pada *Indonesia Tourism Destination Dataset***

Judul di atas memuat masalah yang diangkat (menghitung frekuensi kategori wisata pada deskripsi destinasi) sekaligus algoritma yang dipilih (iteratif dan rekursif), sesuai ketentuan deskripsi tugas besar.

---

## 2. Nama Anggota

| No | Nama | NIM |
|---|---|---|
| 1 | Fadhlil Nauri Mahri jar | 2211102339 |
| 2 | Naufal Hanif Saputra | 109082500209 |
| 3 | Mahardhika Putra Azlian | 109082500025 |

---

## 3. Deskripsi Studi Kasus Permasalahan

Objek studi kasus adalah *Indonesia Tourism Destination Dataset* yang tersedia di Kaggle
(`https://www.kaggle.com/datasets/aprabowo/indonesia-tourism-destination`). Dataset ini
memuat 437 baris destinasi wisata dengan kolom antara lain `Place_Id`, `Place_Name`,
`Description`, `Category`, `City`, `Price`, `Rating`, `Time_Minutes`, `Coordinate`, `Lat`, dan
`Long`.

Permasalahan yang diangkat adalah **menghitung frekuensi kemunculan kategori wisata
(misalnya "pantai", "gunung", "budaya") di dalam teks deskripsi destinasi**, bukan sekadar
membaca kolom `Category`. Hal ini relevan karena deskripsi bebas sering memuat beberapa
kategori sekaligus, sehingga kolom kategori tunggal tidak cukup untuk menggambarkan isi
deskripsi.

Kata kunci yang dipakai dalam percobaan:

```
K = ["pantai", "gunung", "budaya", "kuliner", "belanja"]
```

Pencocokan dilakukan secara *case-insensitive* dan tidak saling bertumpang tindih
(mengikuti perilaku `str.count`). Hasil penghitungan pada seluruh 437 deskripsi:

| Kategori | Frekuensi |
|---|---:|
| pantai | 346 |
| gunung | 169 |
| budaya | 81 |
| kuliner | 33 |
| belanja | 16 |

Karena dataset asli hanya memiliki 437 deskripsi sedangkan ukuran input yang diuji
sampai 10.000, deskripsi diulang secara siklis untuk mencapai ukuran input yang diminta.
Perlakuan ini tetap memakai teks asli dataset dan hanya memperbanyak jumlah entri.

---

## 4. Deskripsi Algoritma Iteratif dan Rekursif

### 4.1 Algoritma Iteratif

**Ide.** Menelusuri setiap deskripsi satu per satu menggunakan perulangan `for`. Untuk
setiap deskripsi, tiap kata kunci dihitung kemunculannya dengan fungsi
`count_occurrences` yang memindai teks sekali secara linear.

```
ITERATIF(D, K)
  freq ← {k: 0 | k ∈ K}
  untuk i ← 0 sampai N−1:
      teks ← lowercase(D[i])
      untuk setiap k pada K:
          freq[k] ← freq[k] + hitung_kemunculan(teks, k)
  kembalikan freq
```

**Justifikasi.** Permasalahan hanya memerlukan akumulasi hitungan atas senarai linear;
tidak ada submasalah yang saling bergantung. Karena itu iterasi merupakan bentuk paling
alami: setiap deskripsi cukup dibaca sekali dan tidak diperlukan tumpukan pemanggilan.

**Kompleksitas.** Misalkan N = jumlah deskripsi, K = jumlah kata kunci, L = rata-rata
panjang deskripsi.

```
T_iter(N) = N × K × O(L) = O(N·K·L)
```

Karena K dan L konstan terhadap ukuran input, kelas kompleksitasnya **O(N)** dengan
ruang **O(K)** untuk tabel frekuensi.

### 4.2 Algoritma Rekursif

**Ide.** Operasi penjumlahan frekuensi bersifat asosiatif, sehingga kumpulan deskripsi
dapat dibagi dua. Masing-masing bagian dihitung secara rekursif, lalu hasilnya digabung.

```
REKURSIF(D, lo, hi, K)
  jika lo ≥ hi: kembalikan {k: 0 | k ∈ K}
  jika hi − lo = 1:                         ▷ kasus dasar: satu deskripsi
      teks ← lowercase(D[lo])
      kembalikan {k: hitung_kemunculan(teks, k) | k ∈ K}
  mid ← (lo + hi) / 2
  kiri  ← REKURSIF(D, lo, mid, K)
  kanan ← REKURSIF(D, mid, hi, K)
  kembalikan GABUNGKAN(kiri, kanan)
```

**Justifikasi.** Pendekatan rekursif dimungkinkan karena masalah dapat dipecah menjadi
submasalah identik (menghitung frekuensi pada bagian deskripsi) dan hasilnya digabung
dengan penjumlahan — sesuai prinsip *divide-and-conquer*. Namun pembagian ini tidak
mengurangi jumlah deskripsi yang harus dibaca.

**Kompleksitas.**

```
T_rec(N) = 2·T_rec(N/2) + O(K·L)
```

Dengan Teorema Master (a = 2, b = 2, f(N) = Θ(K·L) = Θ(1), dan N^{log₂2} = N) diperoleh
**Θ(N·K·L) ≈ O(N)**. Jumlah pemanggilan fungsi adalah 2N − 1, kedalaman tumpukan log₂ N,
dan ruang tambahan **O(K·log N)** karena tabel frekuensi digabung di setiap level.

### 4.3 Implementasi Aplikasi

Aplikasi dibuat dalam dua bentuk: `app.html` (web mandiri, satu file) dan notebook Colab
interaktif. Keduanya memenuhi lima fitur wajib dari deskripsi tugas:

| Fitur wajib | Implementasi |
|---|---|
| Antar muka utama | Halaman judul, panel pengaturan, dan penjelasan studi kasus |
| User memilih iteratif / rekursif | Dropdown *Algoritma* (Iteratif, Rekursif, Keduanya) |
| User menentukan input size | Input angka/slider N = 1…10000 + tombol cepat |
| Tabel perbandingan running time | Tabel N, waktu iteratif, waktu rekursif, selisih, rasio |
| Visualisasi grafik | Grafik garis *running time* vs ukuran input (skala log) |

Pengukuran memakai `performance.now()` (browser) atau `time.perf_counter()` (Python),
dirata-ratakan dari 7 pengulangan dengan satu kali *warm-up*.

---

## 5. Grafik Perbandingan *Running Time*

Grafik di bawah dihasilkan dari pengukuran pada dataset asli (437 deskripsi, kata kunci
`pantai, gunung, budaya, kuliner, belanja`) di lingkungan **Google Colab** untuk ukuran
input 1, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, dan 10000. Sumbu X memakai skala
logaritmik agar rentang ukuran input yang luas dapat dibaca.

![Grafik perbandingan running time iteratif vs rekursif](benchmark_chart.png)

**Tabel hasil pengukuran (rata-rata 7 kali, dalam milidetik):**

| N | Iteratif (ms) | Rekursif (ms) | Selisih (ms) | Rasio Rek/Iter |
|---:|---:|---:|---:|---:|
| 1 | 1.918 | 1.327 | −0.591 | 0.69 |
| 10 | 7.839 | 4.302 | −3.537 | 0.55 |
| 20 | 10.919 | 11.097 | 0.178 | 1.02 |
| 50 | 33.816 | 35.820 | 2.004 | 1.06 |
| 100 | 72.999 | 77.206 | 4.207 | 1.06 |
| 200 | 225.477 | 321.802 | 96.325 | 1.43 |
| 500 | 385.841 | 393.879 | 8.038 | 1.02 |
| 1000 | 1070.013 | 779.113 | −290.900 | 0.73 |
| 2000 | 1912.895 | 1858.398 | −54.498 | 0.97 |
| 5000 | 4529.377 | 4507.103 | −22.274 | 1.00 |
| 10000 | 9174.054 | 9249.299 | 75.245 | 1.01 |

Data mentah tersimpan di `benchmark_results.csv` dan gambar grafik di
`benchmark_chart.png`.

---

## 6. Analisis Perbandingan Kedua Algoritma

**Kesesuaian teori dengan percobaan.** Kedua algoritma berada pada kelas kompleksitas yang
sama, yaitu O(N·K·L) ≈ O(N). Data percobaan mendukung hal ini: ketika N naik sepuluh kali
(dari 100 ke 1000), waktu iteratif naik dari 73,0 ms menjadi 1070,0 ms; dari 1000 ke 10000
waktunya naik menjadi 9174,1 ms. Pertumbuhan ini linear terhadap N.

**Rasio waktu.** Rasio rekursif/iteratif berkisar antara 0,55 sampai 1,43 dan berfluktuasi
di sekitar 1,00. Fluktuasi ini menunjukkan kedua algoritma melakukan jumlah kerja yang
sebanding; selisih yang muncul lebih banyak dipengaruhi oleh faktor lingkungan seperti
*garbage collector*, penjadwalan proses, dan *cache*, bukan oleh perbedaan kelas
kompleksitas.

**Overhead rekursi.** Secara teoretis algoritma rekursif melakukan 2N − 1 pemanggilan
fungsi dan N − 1 operasi penggabungan kamus. Overhead ini terlihat misalnya pada N = 200
(rasio 1,43). Namun pada N = 1000 rekursif tercatat lebih cepat (0,73×), dan pada N = 10000
keduanya hampir sama (1,01×); ini kembali menegaskan bahwa selisihnya berada dalam batas
noise pengukuran dan tidak boleh diartikan sebagai perbedaan kelas kompleksitas.

**Kesimpulan efisiensi.** Untuk studi kasus ini, **algoritma iteratif lebih tepat**
digunakan karena:

1. kompleksitas waktunya sama dengan rekursif, sehingga rekursi tidak memberi keuntungan
   asymptotically;
2. ruang yang dipakai lebih kecil, O(K) berbanding O(K·log N);
3. tidak ada overhead pemanggilan fungsi maupun penggabungan hasil;
4. tidak berisiko melimpahnya tumpukan pemanggilan (*stack overflow*).

Algoritma rekursif tetap valid dan dapat diimplementasikan, tetapi keunggulannya hanya
terletak pada kemudahan penalaran secara *divide-and-conquer*, bukan pada efisiensi.

**Ancaman validitas.** Pengukuran dilakukan pada runtime Google Colab dengan beban
bersama, jumlah deskripsi asli terbatas (437) sehingga untuk N besar teks diulang, dan
waktu diukur dengan resolusi milidetik. Meskipun demikian, pola linear dan rasio ≈ 1
konsisten dengan analisis Teorema Master, sehingga kesimpulan tetap dapat diterima.

---

## 7. Referensi

1. Aprabowo. (2022). *Indonesia Tourism Destination Dataset*. Kaggle.
   https://www.kaggle.com/datasets/aprabowo/indonesia-tourism-destination
2. Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2013). *Introduction to
   Algorithms* (3rd ed.). MIT Press. — Teorema Master dan analisis *divide-and-conquer*.
3. Munir, R. (2011). *Matematika Diskrit* (Edisi Revisi). Informatika Bandung. — Analisis
   kompleksitas algoritma iteratif dan rekursif.
4. Sedgewick, R., & Wayne, K. (2011). *Algorithms* (4th ed.). Addison-Wesley. — Prinsip
   perbandingan efisiensi algoritma.

---

### Lampiran — File yang dihasilkan

| File | Keterangan |
|---|---|
| `aka_tugas_besar_colab.ipynb` | Notebook Colab berisi 7 sel (1 judul + 6 sel kode) |
| `app.html` | Aplikasi web mandiri dengan 5 fitur wajib |
| `dataset.js` | 437 deskripsi asli dari dataset Kaggle (untuk `app.html`) |
| `benchmark.py` | Skrip benchmark Python (pandas tidak diperlukan) |
| `benchmark_results.csv` | Tabel hasil pengukuran |
| `benchmark_chart.png` | Grafik perbandingan *running time* |
| `README.md` | Petunjuk menjalankan aplikasi dan benchmark |
