import threading

def trabajador(nombre, puesto, horas):
    horas *= 12
    print("Nombre: ", nombre, "Puesto: ", puesto, "Horas trabajadas: ", horas,"$")


hilo1 = threading.Thread(target=trabajador, args=("Paco", "Boss", 40, ))
hilo2 = threading.Thread(target=trabajador, args=("Ruben", "IT", 400, ))
hilo3 = threading.Thread(target=trabajador, args=("Paula", "SubBOSS", 150))

hilo1.start()
hilo2.start()
hilo3.start()


hilo1.join()
hilo2.join()
hilo3.join()
