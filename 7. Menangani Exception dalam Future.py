import concurrent.futures

def risky_task(x):
    if x == 2:
        raise ValueError("Something went wrong!")
    return x

with concurrent.futures.ThreadPoolExecutor() as executor:
    futures = {executor.submit(risky_task, i): i for i in range(5)}
    
    for future in concurrent.futures.as_completed(futures):
        try:
            result = future.result()
            print("Result:", result)
        except Exception as e:
            print("Error:", e)
# Fungsi: Menangani exception yang mungkin terjadi dalam future.
# Kondisi: Ketika Anda perlu memastikan bahwa kesalahan dapat ditangani dengan baik saat menjalankan tugas asynchronous.
