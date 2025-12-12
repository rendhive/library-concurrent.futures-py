import concurrent.futures
import time

def sleep_and_return(n):
    time.sleep(n)
    return n

with concurrent.futures.ThreadPoolExecutor() as executor:
    futures = {executor.submit(sleep_and_return, i): i for i in [3, 1, 2]}
    
    for future in concurrent.futures.as_completed(futures):
        result = future.result()
        print("Task completed with result:", result)
# Fungsi: Mengambil hasil dari futures yang telah selesai menggunakan as_completed().
# Kondisi: Ketika Anda ingin menangani hasil segera setelah selesai tanpa menunggu semua tugas.
