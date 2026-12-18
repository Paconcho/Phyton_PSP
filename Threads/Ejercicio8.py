import threading
import time

def fabricar(maquina, piezas):
    print("La maquina", maquina, "comienza a fabricar", piezas, "piezas")
    time.sleep(piezas * 0.5)
    print("La maquina", maquina, "ha terminado")
    



hilo1 = threading.Thread(target=fabricar, args=(1, 4))
hilo2 = threading.Thread(target=fabricar, args=(2, 6))
hilo3 = threading.Thread(target=fabricar, args=(3, 3))

hilo1.start()
hilo2.start()
hilo3.start()


hilo1.join()
hilo2.join()
hilo3.join()
