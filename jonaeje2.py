import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Jonathan")


print(Fore.BLUE + titulo + Style.RESET_ALL)

print(Fore.RED + "Texto en color rojo")

#----------------------------------------------------------
print("\n--- PROGRAMA 2: Registro de Tareas ---")
cantidad = int(input("¿Cuántas tareas deseas ingresar? "))
tareas = []

for i in range(cantidad):
    tarea = input(f"Ingrese la tarea #{i + 1}: ")
    tareas.append(tarea)

print("\nTareas registradas:")

for i in range(len(tareas)):
    print(f"Tarea {i + 1}: {tareas[i]}")