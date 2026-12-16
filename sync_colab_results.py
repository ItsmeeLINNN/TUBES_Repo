"""Sinkronkan hasil benchmark lokal dengan angka hasil run di Google Colab."""
import csv
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = [
    (1, 1.918, 1.327),
    (10, 7.839, 4.302),
    (20, 10.919, 11.097),
    (50, 33.816, 35.820),
    (100, 72.999, 77.206),
    (200, 225.477, 321.802),
    (500, 385.841, 393.879),
    (1000, 1070.013, 779.113),
    (2000, 1912.895, 1858.398),
    (5000, 4529.377, 4507.103),
    (10000, 9174.054, 9249.299),
]

with open(os.path.join(BASE, "benchmark_results.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["N", "iteratif_ms", "rekursif_ms", "selisih_ms", "rasio_rek_iter"])
    for n, ti, tr in DATA:
        w.writerow([n, f"{ti:.6f}", f"{tr:.6f}", f"{tr - ti:.6f}",
                    f"{tr / ti if ti else 0:.4f}"])

xs = [r[0] for r in DATA]
plt.figure(figsize=(8, 5))
plt.plot(xs, [r[1] for r in DATA], "o-", color="#2563eb", label="Iteratif")
plt.plot(xs, [r[2] for r in DATA], "s-", color="#dc2626", label="Rekursif")
plt.xscale("log")
plt.xlabel("Ukuran input (N, skala log)")
plt.ylabel("Running time (ms)")
plt.title("Perbandingan Iteratif vs Rekursif - Frekuensi Kategori Wisata (Colab)")
plt.grid(True, alpha=.3)
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(BASE, "benchmark_chart.png"), dpi=150)
print("benchmark_results.csv dan benchmark_chart.png disinkronkan dengan hasil Colab")
