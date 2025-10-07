# Program Kasir Sederhana dengan Diskon

# Input jumlah macam barang
jumlah_barang = int(input("Masukkan jumlah macam barang yang dibeli: "))
total = 0

# Perulangan untuk setiap barang
for i in range(1, jumlah_barang + 1):
    harga = int(input(f"Masukkan harga barang ke-{i}: "))
    jumlah = int(input(f"Masukkan jumlah barang ke-{i}: "))
    total = total + (harga * jumlah)

# Percabangan untuk menentukan diskon
if total >= 500000:
    diskon = 0.20
elif total >= 250000:
    diskon = 0.10
elif total >= 100000:
    diskon = 0.05
else:
    diskon = 0

# Hitung total diskon dan total akhir
total_diskon = total * diskon
total_akhir = total - total_diskon

# Output hasil
print("\n========= Rincian Belanja =========")
print(f"Total sebelum diskon : Rp {total:,}")
print(f"Diskon               : Rp {total_diskon:,}")
print(f"Total yang dibayar   : Rp {total_akhir:,}")
