# =========================================================
# 0/1 KNAPSACK PROBLEM - DYNAMIC PROGRAMMING
# Kasus: Pemilihan Menu Makanan Sehat
# Menampilkan RUNNING DATA (Proses Seleksi)
# =========================================================

def knapsack(W, weights, values, items, n):
    dp = [[0 for _ in range(W + 1)] for _ in range(n + 1)]

    print("\n=== PROSES PENGISIAN TABEL DP ===")
    for i in range(1, n + 1):
        print(f"\nItem ke-{i} : {items[i-1]}")
        for w in range(W + 1):
            if weights[i - 1] <= w:
                ambil = values[i - 1] + dp[i - 1][w - weights[i - 1]]
                tidak_ambil = dp[i - 1][w]
                dp[i][w] = max(ambil, tidak_ambil)
            else:
                dp[i][w] = dp[i - 1][w]

        print(f"→ Nilai maksimum sementara (kapasitas {W}) = {dp[i][W]}")

    # ================= BACKTRACKING =================
    print("\n=== PROSES BACKTRACKING (PENENTUAN ITEM TERPILIH) ===")
    w = W
    selected = [False] * n

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected[i - 1] = True
            print(f"Ambil  : {items[i-1]} ({weights[i-1]} kkal)")
            w -= weights[i - 1]
        else:
            print(f"Tidak  : {items[i-1]}")

    return dp[n][W], selected


# ===================== DATA MAKANAN =====================
items = [
    "Nasi Putih",
    "Nasi Merah",
    "Dada Ayam Rebus",
    "Ikan Tuna Panggang",
    "Telur Rebus",
    "Tahu Kukus",
    "Tempe Panggang",
    "Sayur Bayam",
    "Sayur Brokoli",
    "Kentang Rebus"
]

weights = [200, 180, 170, 190, 80, 100, 150, 50, 60, 160]  # Kalori
values  = [15, 20, 28, 30, 12, 16, 22, 10, 11, 18]       # Nilai gizi

# ===================== KAPASITAS =====================
W = 700
n = len(items)

# ===================== EKSEKUSI =====================
max_value, selected = knapsack(W, weights, values, items, n)

# ===================== OUTPUT AKHIR =====================
print("\n" + "=" * 70)
print("HASIL AKHIR 0/1 KNAPSACK PROBLEM")
print("=" * 70)
print(f"Batas Maksimum Kalori : {W} kkal")

total_weight = 0
total_value = 0

print("\n✅ MAKANAN TERPILIH:")
for i in range(n):
    if selected[i]:
        print(f"- {items[i]} ({weights[i]} kkal, nilai {values[i]})")
        total_weight += weights[i]
        total_value += values[i]

print("\n❌ MAKANAN TIDAK TERPILIH:")
for i in range(n):
    if not selected[i]:
        print(f"- {items[i]}")

print("\n📊 RINGKASAN:")
print(f"Total Kalori Terpakai : {total_weight} kkal")
print(f"Nilai Gizi Maksimum  : {total_value}")
print("=" * 70)

print("\nKESIMPULAN:")
print("Algoritma Dynamic Programming memilih kombinasi optimal")
print("dengan proses seleksi bertahap dan backtracking.")
print("=" * 70)
