import concurrent.futures

def print_square(n):
    return n * n

with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
    results = list(executor.map(print_square, range(10)))

print("Kuadrat dari angka:", results)
# Fungsi: Mengelola thread menggunakan ThreadPoolExecutor untuk menjalankan fungsi secara simultan.
# Kondisi: Ketika Anda ingin mengontrol berapa banyak thread yang berjalan bersamaan.
