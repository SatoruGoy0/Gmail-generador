import random
import string
import os

# Ajuste para limpiar pantalla en QPython (funciona en Android y sistemas Unix)
def limpiar_pantalla():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')
limpiar_pantalla()

# Encabezado
print("="*30)
print("     BY: YUSEI")
print("="*30)

# Lista de dominios
dominios = ["@gmail.com", "@outlook.com", "@hotmail.com", "@yahoo.com"]

# Solicitar cantidad de correos (manejo básico de errores para QPython)
try:
    cant = int(input("¿Cuantos correos?: "))
    if cant <= 0:
        print("Por favor, ingresa un número mayor a 0")
    else:
        # Generar y mostrar correos
        for i in range(cant):
            usuario = "".join(random.choices(string.ascii_lowercase + string.digits, k=10))
            correo = usuario + random.choice(dominios)
            print(f"[{i+1}] {correo}")
        print("-" * 30)
except ValueError:
    print("Error: Ingresa un número válido")

# Ajuste para que la consola no se cierre automáticamente en QPython
input("\nPresiona Enter para cerrar...")
