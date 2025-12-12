import concurrent.futures

def return_value(n):
    return n * 10

with concurrent.futures.ThreadPoolExecutor() as executor:
    future = executor.submit(return_value, 7)
    result = future.result()

print("Return value dari future:", result)
# Fungsi: Mendapatkan nilai yang dikembalikan oleh future.
# Kondisi: Ketika Anda ingin mendapatkan hasil dari tugas yang dijadwalkan dalam executor.
