import concurrent.futures
import asyncio

async def async_task(n):
    await asyncio.sleep(n)
    return n

def sync_task(n):
    asyncio.run(async_task(n))

with concurrent.futures.ThreadPoolExecutor() as executor:
    results = list(executor.map(sync_task, [1, 2, 3]))

print("Hasil:", results)
# Fungsi: Menjalankan fungsi asynchronous dengan ThreadPoolExecutor.
# Kondisi: Ketika Anda ingin menggunakan fungsi async dalam thread.
