import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Jonathan")


print(Fore.BLUE + titulo + Style.RESET_ALL)

print(Fore.RED + "Texto en color rojo")

#----------------------------------------------------------------

print("\n--- programa 5: puestos por departamento (anidado) ---")

departamentos = int(input("¿cuántos departamentos hay?: "))
nombres_departamentos = []

for i in range(departamentos):
    nombre = input(f"nombre del departamento #{i + 1}: ")
    nombres_departamentos.append(nombre)
    puestos = int(input(f"¿cuántos puestos tiene {nombre}?: "))
    print(f"\npuestos en {nombre}:")