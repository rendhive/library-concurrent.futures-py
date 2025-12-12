import concurrent.futures

def process_data(n):
    return n + n

with concurrent.futures.ProcessPoolExecutor() as executor:
    results = list(executor.map(process_data, range(5)))

print("Data setelah diproses:", results)
# Fungsi: Menggunakan ProcessPoolExecutor untuk menjalankan proses secara bersamaan.
# Kondisi: Ketika Anda memiliki komputasi berat yang lebih cocok untuk dijalankan di proses terpisah.
