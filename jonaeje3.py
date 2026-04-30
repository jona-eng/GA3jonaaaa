import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Jonathan")


print(Fore.BLUE + titulo + Style.RESET_ALL)

print(Fore.RED + "Texto en color rojo")

#----------------------------------------------------------------------
print("\n--- PROGRAMA 3: Simulación de Logs de Error ---")
errores = int(input("¿Cuántos errores deseas simular? "))

for i in range(1, errores + 1):
    print(f"[ERROR {i}] Fallo detectado en el sistema de base de datos.")