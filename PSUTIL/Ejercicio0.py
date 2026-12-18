import psutil
import time

while True:
    cpu = psutil.cpu_percent(interval=1)
    print(f"Uso de CPU: {cpu}%")
    if cpu > 85:
        print("¡ALERTA! CPU alta")
    
        ram = psutil.virtual_memory()
        print(f"Memoria RAM usada: {ram.percent}%")
    if ram.percent > 85:
        print("¡ALERTA! Memoria RAM alta")
    
        disco = psutil.disk_usage("/")
        print(f"Disco usado: {disco.percent}%")
        if disco.percent > 85:
            print("¡ALERTA! Disco casi lleno")
        
    contador = 0
    for proc in psutil.process_iter(['pid', 'name', 'memory_info']):
        try:
            info = proc.info
            contador += 1
            if contador <= 3:
                print(
                    f"PID: {info['pid']} | "
                    f"Proceso: {info['name']} | "
                    f"RAM: {info['memory_info'].rss/(1024**2)} MB"
                    )
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass
    
time.sleep(3)
    
    
    