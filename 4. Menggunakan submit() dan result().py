import concurrent.futures

def multiply(x, y):
    return x * y

with concurrent.futures.ThreadPoolExecutor() as executor:
    future = executor.submit(multiply, 2, 3)
    result = future.result()
    print("Hasil:", result)
# Fungsi: Menggunakan submit() untuk mengirim tugas dan result() untuk mendapatkan hasilnya.
# Kondisi: Ketika Anda perlu mengeksekusi fungsi dan mendapatkan hasilnya kemudian.
