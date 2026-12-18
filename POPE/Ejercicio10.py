import subprocess

entrada_usuario = input("Introduce el comando que quieres ejecutar (ej: ipconfig): ").strip()

if not entrada_usuario:
    print("No se ha introducido ningún comando.")
    exit()

comando = entrada_usuario.split()

try:
    proceso = subprocess.Popen(
        comando,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8"
    )

    salida, errores = proceso.communicate()

    contenido_a_guardar = salida if salida else errores
    with open("resultado.txt", "w", encoding="oem") as archivo:
        archivo.write(contenido_a_guardar)
    print("\n El resultado se ha guardado correctamente en 'resultado.txt'.")

    codigo = proceso.returncode
    print(f"Código de salida: {codigo}")

    if codigo == 0:
        print("Estado: El comando ha terminado correctamente.")
    else:
        print(f"Estado: El comando finalizó con errores (código {codigo}).")

except FileNotFoundError:
    print(f"\n[ Error] El comando o ejecutable '{comando[0]}' no existe o no se encuentra en el sistema.")
except Exception as e:
    print(f"\n[ Error inesperado] Ocurrió un error al intentar ejecutar el proceso: {e}")