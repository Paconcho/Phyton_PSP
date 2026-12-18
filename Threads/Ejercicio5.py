import threading

def calcular_suma(nombre, inicio, fin):
    suma = 0
    for i in range(inicio, fin + 1):
        suma += i
    print("La suma de los numeros entre: ", inicio, " y ", fin, " es: ", suma)

hilo1 = threading.Thread(target=calcular_suma, args=("hilo 1", 1, 100))
hilo2 = threading.Thread(target=calcular_suma, args=("hilo 2", 101, 200))
hilo3 = threading.Thread(target=calcular_suma, args=("hilo 3", 201, 300))
hilo4 = threading.Thread(target=calcular_suma, args=("hilo 4", 301, 400))

hilo1.start()
hilo2.start()
hilo3.start()
hilo4.start()

hilo1.join()
hilo2.join()
hilo3.join()
hilo4.join()
