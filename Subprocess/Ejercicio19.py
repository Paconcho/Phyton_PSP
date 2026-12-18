import subprocess

salida = subprocess.run(["systeminfo"],shell = True, capture_output = True, text = True, encoding = "cp1252")
print(salida)
