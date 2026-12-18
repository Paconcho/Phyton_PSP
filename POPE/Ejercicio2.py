import subprocess
import time
proceso = subprocess.Popen(["ping", "127.0.0.1", "-n", "4"])
print(f"PID del proceso: {proceso.pid}")

while proceso.poll() is time:
    print("El proceso sigue ejecutandose")
    time.sleep(1)

print("Proceso finalizado")
print(f"El codigo de salida: {proceso.returncode}")