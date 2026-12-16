"""
Benchmark iteratif vs rekursif untuk menghitung frekuensi kategori wisata
pada deskripsi destinasi (Indonesia Tourism Destination Dataset).

Cara pakai:
    python benchmark.py                      # memakai data contoh
    python benchmark.py path/ke/dataset.csv  # memakai CSV asli

Output:
    benchmark_results.csv   -> tabel running time
    benchmark_chart.png     -> grafik perbandingan
"""

import argparse
import csv
import os
import random
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

KEYWORDS = ["pantai", "gunung", "budaya", "kuliner", "belanja"]
SIZES = [1, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000]
REPEATS = 7
PARTS = [
    "pantai", "gunung", "budaya", "kuliner", "belanja", "pasir putih",
    "sunrise", "air terjun", "tempe", "batik", "desa wisata", "kota tua",
    "hutan", "danau", "snorkeling", "candi", "kopi", "sawah",
    "pemandangan indah", "murah",
]


def generate_descriptions(n: int, seed: int = 42):
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        length = rnd.randint(8, 21)
        words = [rnd.choice(PARTS) for _ in range(length)]
        out.append(f"Destinasi {i + 1}: " + " ".join(words) + ".")
    return out


def load_descriptions(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    header = rows[0]
    idx = next((i for i, h in enumerate(header) if "desc" in h.lower()), None)
    if idx is None:
        idx = 1 if len(header) > 1 else 0
    return [r[idx] if idx < len(r) else "" for r in rows[1:]]


# ---------- inti algoritma ----------
def count_occurrences(text, needle):
    """Hitung kemunculan non-overlapping (setara str.count)."""
    if not needle:
        return 0
    cnt, i, step = 0, 0, len(needle)
    while i <= len(text) - step:
        if text[i:i + step] == needle:
            cnt += 1
            i += step
        else:
            i += 1
    return cnt


def iterative(descriptions, keywords):
    """Iteratif: O(N * K * L), ruang O(K)."""
    freq = {k: 0 for k in keywords}
    for desc in descriptions:
        teks = desc.lower()
        for k in keywords:
            freq[k] += count_occurrences(teks, k)
    return freq


def recursive(descriptions, lo, hi, keywords):
    """Rekursif divide-and-conquer: O(N * K * L), ruang O(K log N)."""
    if lo >= hi:
        return {k: 0 for k in keywords}
    if hi - lo == 1:
        teks = descriptions[lo].lower()
        return {k: count_occurrences(teks, k) for k in keywords}
    mid = (lo + hi) // 2
    left = recursive(descriptions, lo, mid, keywords)
    right = recursive(descriptions, mid, hi, keywords)
    out = {k: left.get(k, 0) + right.get(k, 0) for k in keywords}
    for k, v in right.items():
        out.setdefault(k, v)
    return out


def measure(fn, *args):
    fn(*args)  # warm-up: menghindari biaya inisialisasi pada pengukuran pertama
    total = 0.0
    for _ in range(REPEATS):
        t0 = time.perf_counter()
        fn(*args)
        total += time.perf_counter() - t0
    return total / REPEATS


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv", nargs="?", help="path CSV dataset (opsional)")
    args = ap.parse_args()

    default_csv = os.path.join(os.path.dirname(__file__), "dataset", "tourism_with_id.csv")
    path = args.csv or (default_csv if os.path.exists(default_csv) else None)
    source = load_descriptions(path) if path else generate_descriptions(10000)
    print(f"Sumber: {path or 'data contoh'} | jumlah deskripsi: {len(source):,}")

    def expand(descs, n):
        """Ulangi deskripsi secara siklis bila jumlah asli < ukuran input."""
        if len(descs) >= n:
            return descs[:n]
        return [descs[i % len(descs)] for i in range(n)] if descs else [""] * n

    rows = []
    for n in SIZES:
        data = expand(source, n)
        t_iter = measure(iterative, data, KEYWORDS) * 1000
        t_rec = measure(recursive, data, 0, len(data), KEYWORDS) * 1000
        rows.append((n, t_iter, t_rec))
        print(f"N={n:>6,}  iteratif={t_iter:8.4f} ms  rekursif={t_rec:8.4f} ms "
              f" rasio={t_rec / t_iter if t_iter else 0:6.2f}x")

    with open("benchmark_results.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["N", "iteratif_ms", "rekursif_ms", "selisih_ms", "rasio_rek_iter"])
        for n, ti, tr in rows:
            w.writerow([n, f"{ti:.6f}", f"{tr:.6f}", f"{tr - ti:.6f}",
                        f"{tr / ti if ti else 0:.4f}"])

    xs = [r[0] for r in rows]
    plt.figure(figsize=(8, 5))
    plt.plot(xs, [r[1] for r in rows], "o-", color="#2563eb", label="Iteratif")
    plt.plot(xs, [r[2] for r in rows], "s-", color="#dc2626", label="Rekursif")
    plt.xscale("log")
    plt.xlabel("Ukuran input (N, skala log)")
    plt.ylabel("Running time (ms)")
    plt.title("Perbandingan Iteratif vs Rekursif — Frekuensi Kategori Wisata")
    plt.grid(True, alpha=.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig("benchmark_chart.png", dpi=150)
    print("\nFrekuensi kategori pada seluruh dataset:", iterative(source, KEYWORDS))
    print("Tersimpan: benchmark_results.csv, benchmark_chart.png")


if __name__ == "__main__":
    main()
