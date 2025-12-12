import concurrent.futures

def square(n):
    return n * n

with concurrent.futures.ProcessPoolExecutor() as executor:
    results = executor.map(square, range(5))

print(list(results))
# Fungsi: Menjalankan pekerjaan dalam proses menggunakan ProcessPoolExecutor.
# Kondisi: Ketika Anda ingin melakukan komputasi yang berat dan membutuhkan pemrosesan paralel menggunakan beberapa CPU.
