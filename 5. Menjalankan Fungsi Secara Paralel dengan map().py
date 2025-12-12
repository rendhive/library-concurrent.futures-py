import concurrent.futures

def add(x, y):
    return x + y

with concurrent.futures.ThreadPoolExecutor() as executor:
    results = executor.map(add, range(5), range(5, 10))

print(list(results))
# Fungsi: Menggunakan map() untuk menjalankan fungsi di atas dua iterable secara bersamaan.
# Kondisi: Ketika Anda ingin menerapkan fungsi yang sama pada dua atau lebih set data.
