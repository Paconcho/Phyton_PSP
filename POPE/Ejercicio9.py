import subprocess
import time

inicio = time.time()
limite_tiempo = 5.0 

proceso = subprocess.Popen(["ping", "127.0.0.1", "-t"])
print(f"PID: {proceso.pid}")

while proceso.poll() is None:
    if time.time() - inicio >= limite_tiempo:
        print("\n¡Tiempo límite alcanzado (5 segundos)! Deteniendo el proceso...")
        proceso.terminate()
        break
    
    time.sleep(0.5)

proceso.wait()

print(f"Código de salida: {proceso.returncode}")
