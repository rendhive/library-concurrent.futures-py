import concurrent.futures

def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)

with concurrent.futures.ProcessPoolExecutor() as executor:
    results = executor.map(factorial, range(6))

print(list(results))
# Fungsi: Menggunakan ProcessPoolExecutor untuk komputasi yang memerlukan banyak CPU.
# Kondisi: Ketika Anda memiliki tugas komputasi berat yang mendapatkan keuntungan dari pemrosesan paralel.
