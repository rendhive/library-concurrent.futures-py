import concurrent.futures
import time

def sleep_and_return(n):
    time.sleep(n)
    return f"Slept for {n} seconds"

executor = concurrent.futures.ThreadPoolExecutor()
futures = {executor.submit(sleep_and_return, i): i for i in range(3)}

# Manual shutdown
time.sleep(1)
executor.shutdown(wait=False)  # Settle task but do not wait for existing futures to complete

print("Executor dihentikan.")
# Fungsi: Menghentikan executor secara manual.
# Kondisi: Ketika Anda ingin menghentikan executor tanpa menunggu semua task selesai.
