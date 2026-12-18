import time

tiempo = time.localtime()

hora_actual = time.strftime("%H:%M:%S", tiempo)
dia_actual = time.strftime("%d/%m/%Y", tiempo)

print("La hora actual es " + hora_actual + " y el día es " + dia_actual)


