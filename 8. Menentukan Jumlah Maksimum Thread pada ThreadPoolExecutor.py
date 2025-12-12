import concurrent.futures

def task(n):
    return n * n

max_workers = 3
with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
    result = executor.map(task, range(5))

print(list(result))
# Fungsi: Menentukan jumlah maksimum thread di dalam ThreadPoolExecutor.
# Kondisi: Ketika Anda ingin mengontrol jumlah threads yang berjalan bersamaan.
