import psutil

cpu = psutil.cpu_percent(interval = 1)    
print(f"El uso de CPU es de {cpu}")
    
if cpu > 70:
    print("La CPU esta trabajando mucho")
else:
    print("La CPU esta tranquila")