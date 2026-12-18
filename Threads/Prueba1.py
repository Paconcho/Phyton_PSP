import threading

def Saludo():
    print("Hola")
    
t = threading.Thread(target = Saludo)
t.start()
print("Hola")

