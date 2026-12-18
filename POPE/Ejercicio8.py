import subprocess
import time

proceso = subprocess.Popen(["ping", "127.0.0.1", "-t"])
print(f"PID: {subprocess.pid}")
time.sleep(5)

if proceso.poll() is None:
    proceso.kill()
    
proceso.wait()
print(f"Codigo de salida (kill): {proceso.returncode}")