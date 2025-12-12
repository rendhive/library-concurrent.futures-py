import concurrent.futures
import subprocess

def run_command(command):
    return subprocess.run(command, shell=True, capture_output=True)

commands = ["echo Hello", "echo World"]

with concurrent.futures.ThreadPoolExecutor() as executor:
    results = list(executor.map(run_command, commands))

for result in results:
    print(result.stdout.decode().strip())
# Fungsi: Menjalankan perintah shell secara asynchronous menggunakan futures.
# Kondisi: Ketika Anda ingin mengeksekusi perintah sistem dari dalam program.
