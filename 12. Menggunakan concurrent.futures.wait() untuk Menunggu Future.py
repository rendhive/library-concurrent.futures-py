import concurrent.futures
import time

def sleep_task(n):
    time.sleep(n)
    return n

with concurrent.futures.ThreadPoolExecutor() as executor:
    futures = [executor.submit(sleep_task, i) for i in range(3)]
    
    done, not_done = concurrent.futures.wait(futures, timeout=2)

print("Tasks completed:", [f.result() for f in done])
# Fungsi: Menggunakan wait() untuk menunggu task selesai dan mendapatkan daftar hasil.
# Kondisi: Ketika Anda ingin menunggu beberapa task bersamaan dan tidak memblokir eksekusi.
