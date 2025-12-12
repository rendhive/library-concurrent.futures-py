import concurrent.futures
import time

def time_consumer(n):
    time.sleep(n)
    return n

with concurrent.futures.ThreadPoolExecutor() as executor:
    future = executor.submit(time_consumer, 5)
    try:
        result = future.result(timeout=2)  # Menetapkan timeout
    except concurrent.futures.TimeoutError:
        print("Task exceeded the timeout!")
# Fungsi: Menetapkan timeout pada eksekusi future.
# Kondisi: Ketika Anda ingin memastikan bahwa fungsi tidak berjalan lebih lama dari yang diharapkan.
