import threading

def analizar_temperaturas(estacion, temperaturas):
    maxima = max(temperaturas)
    minima = min(temperaturas)
    media = sum(temperaturas) / 5
    print("Temp. Max: ", maxima, "Temp. Min: ", minima, "Temp. Media", media)
    

Estación_Norte =  (12, 15, 14, 18, 16)
Estación_Sur = (22, 25, 27, 24, 26)
Estación_Centro = (17, 19, 16, 20, 18)

hilo1 = threading.Thread(target=analizar_temperaturas, args=("Norte", Estación_Norte))
hilo2 = threading.Thread(target=analizar_temperaturas, args=("Sur", Estación_Sur))
hilo3 = threading.Thread(target=analizar_temperaturas, args=("Centro", Estación_Centro))

hilo1.start()
hilo2.start()
hilo3.start()


hilo1.join()
hilo2.join()
hilo3.join()
