import concurrent.futures

def process_item(item):
    return f"Processed {item}"

items = ["item1", "item2", "item3"]

with concurrent.futures.ThreadPoolExecutor() as executor:
    results = list(executor.map(process_item, items))

print("Hasil:", results)
# Fungsi: Menggunakan argument kustom dalam job yang dijalankan di ThreadPool.
# Kondisi: Ketika Anda memiliki daftar item yang ingin diproses secara simultan.
