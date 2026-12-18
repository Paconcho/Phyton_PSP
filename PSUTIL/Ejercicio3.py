import psutil

ruta = "C:\\"

disco = psutil.disk_usage(ruta)

total = disco.total / (1024 ** 3)
libre = disco.free / (1024 ** 3)
usado = disco.percent

print(f"-> El espacio total del disco es de {total: .2f}")
print(f"-> El espacio libre en el disco es de {libre: .2f}")
print(f"-> El porcentaje del disco usado es de {usado} %")


