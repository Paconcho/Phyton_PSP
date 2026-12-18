import psutil

ram = psutil.virtual_memory()

total = ram.total / (1024 ** 3)
disponible = ram.available / (1024 ** 3)
uso = ram.percent

print(f"-> Memoria RAM total: {total} GB")
print(f"-> Memoria RAM disponible: {disponible} GB")
print(f"-> Porcentaje exacto de uso: {uso}%")

