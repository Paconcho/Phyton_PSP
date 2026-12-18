import subprocess

proceso = subprocess.Popen(
    ["ipconfig"], stdout=subprocess.PIPE, text=True, encoding="oem"
)

salida = proceso.communicate()

print("Salida de ipconfig: ")
print(salida)
print(f"Codigo de salida: {proceso.returncode}")