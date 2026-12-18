import subprocess

proceso = subprocess.Popen(["ping", "127.0.0.1", "-n", "5"])
print(f"poll() al iniciar: {proceso.poll}")
codigo = proceso.wait()
print("poll() despues de wait(){proceso.poll()}")
print(f"Returncode; {proceso.returncode}")
