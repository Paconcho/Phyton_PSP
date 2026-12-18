import threading
import time

def descargar_archivo(nombre_archivo, tiempo):
    print("Comenzando las descarga: ", nombre_archivo)
    time.sleep(tiempo)
    print("La decarga ha finalizado: ", nombre_archivo)
    

hilo1 = threading.Thread(target=descargar_archivo, args=("documento.pdf", 3))
hilo2 = threading.Thread(target=descargar_archivo, args=("imagen.jpg", 5))
hilo3 = threading.Thread(target=descargar_archivo, args=("documento.csv", 2))
hilo4 = threading.Thread(target=descargar_archivo, args=("video.mp4", 4))

hilo1.start()
hilo2.start()
hilo3.start()
hilo4.start()

hilo1.join()
hilo2.join()
hilo3.join()
hilo4.join()

print("Todos las descargas han finalizado.")