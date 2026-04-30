import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Jonathan")


print(Fore.BLUE + titulo + Style.RESET_ALL)

print(Fore.RED + "Texto en color rojo")

#-----------------------------------------------------------------------------

print("\n--- PROGRAMA 1: Registro de Asistencia ---")
total_empleados = int(input("Ingrese el número de empleados a registrar: "))
contador = 0
asistentes = []

while contador < total_empleados:
    nombre = input(f"Ingrese el nombre del empleado #{contador + 1}: ")
    asistentes.append(nombre)
    print(f"{nombre} ha sido registrado.")
    contador += 1

print("\nListado completo:")
for persona in asistentes:
    print("- " + persona)