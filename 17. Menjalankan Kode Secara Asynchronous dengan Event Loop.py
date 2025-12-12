import concurrent.futures
import asyncio

async def async_func(n):
    await asyncio.sleep(n)
    return n * 100

def run_sync_func(n):
    return asyncio.run(async_func(n))

numbers = [1, 2, 3]

with concurrent.futures.ThreadPoolExecutor() as executor:
    results = list(executor.map(run_sync_func, numbers))

print("Hasil:", results)
# Fungsi: Menjalankan fungsi asynchronous dalam executor menggunakan event loop.
# Kondisi: Ketika Anda ingin mengintegrasikan async function dalam model eksekusi tradisional.
