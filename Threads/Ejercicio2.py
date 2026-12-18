import threading
import time

def cuenta_atras(numero):
    for i in range(numero, - 1, -1):
       print("Cuenta atras: ", i) 
       time.sleep(1)


hilo1 = threading.Thread(target=cuenta_atras, args=(5, ))
hilo2 = threading.Thread(target=cuenta_atras, args=(8, ))
hilo3 = threading.Thread(target=cuenta_atras, args=(10, ))

hilo1.start()
hilo2.start()
hilo3.start()

hilo1.join()
hilo2.join()
hilo3.join()

print("Todos los hilos han terminado.")