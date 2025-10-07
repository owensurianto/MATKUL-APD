# Menu Minuman
print("==== Menu Minuman ====")
print("1. Es teh")
print("2. Kopi")
print("3. Jus Alpukat")
print("4. Es jeruk")
print("5. Air Mineral")
# Daftar pesanan minuman
pesanan = []

# Menambah pesanan
pesanan.append(input("Minuman Yang Dipesan:\n1. "))
pesanan.append(input("2. "))
pesanan.append(input("3. "))

# Menampilkan daftar
print("Daftar Pesanan:")
for item in pesanan:
    print(item)

# Menghapus pesanan terakhir
pesanan.pop()
print("Pesanan setelah satu dihapus:", pesanan)
