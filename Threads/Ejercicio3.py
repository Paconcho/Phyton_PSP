import threading

def cuadrado_numero(numeros):
    for numero in numeros:
        cuadrado = numero ** 2
        print("Numero: ", numero, "Cuadrado: ", cuadrado)

lista1 = (1, 2, 3, 4, 5)
lista2 = (6, 7 ,8 , 9, 10)
lista3 = (11, 12, 13, 14, 15)

hilo1 = threading.Thread(target=cuadrado_numero, args=(lista1, ))
hilo2 = threading.Thread(target=cuadrado_numero, args=(lista2, ))
hilo3 = threading.Thread(target=cuadrado_numero, args=(lista3, ))

hilo1.start()
hilo2.start()
hilo3.start()

hilo1.join()
hilo2.join()
hilo3.join()

print("Todos los hilos han terminado.")