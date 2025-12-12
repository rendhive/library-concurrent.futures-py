import concurrent.futures
import time

def controlled_sleep(n):
    time.sleep(n)
    return f"Slept for {n} seconds"

with concurrent.futures.ThreadPoolExecutor() as executor:
    futures = [executor.submit(controlled_sleep, i) for i in range(1, 4)]
    for future in concurrent.futures.as_completed(futures):
        print(future.result())
# Fungsi: Menggunakan futures untuk mengendalikan bagaimana eksekusi dan hasilnya diterima.
# Kondisi: Ketika Anda ingin menangani hasil seiring dengan selesai tugasnya secara individual.
