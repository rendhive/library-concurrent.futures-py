import concurrent.futures

def worker(n):
    return n * n

with concurrent.futures.ThreadPoolExecutor() as executor:
    futures = [executor.submit(worker, i) for i in range(5)]
    
    for future in concurrent.futures.as_completed(futures):
        print(future.result())
# Fungsi: Menjalankan pekerjaan dalam thread menggunakan ThreadPoolExecutor.
# Kondisi: Ketika Anda ingin menjalankan sejumlah tugas secara bersamaan di dalam thread.
