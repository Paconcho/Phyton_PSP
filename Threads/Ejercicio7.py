import threading
import time

# Función que ejecutará cada hilo
def mostrar_mensaje(mensaje, repeticiones):
    for i in range(1, repeticiones + 1):
        print(f"Iteración {i}: {mensaje}")
        time.sleep(0.75) 


    hilo1 = threading.Thread(
        target=mostrar_mensaje, args=("Hola desde el Hilo 1", 3)
    )
    hilo2 = threading.Thread(
        target=mostrar_mensaje, args=("Saludos desde el Hilo 2", 4)
    )
    hilo3 = threading.Thread(
        target=mostrar_mensaje, args=("Mensaje del Hilo 3", 2)
    )

    hilo1.start()
    hilo2.start()
    hilo3.start()

    hilo1.join()
    hilo2.join()
    hilo3.join()

    print("Todos los hilos han terminado.")