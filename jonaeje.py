import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Jonathan")


print(Fore.BLUE + titulo + Style.RESET_ALL)

print(Fore.RED + "Texto en color rojo")

#------------------------------------------------------------------

print("\n--- programa 4: carga de servidores (anidado) ---")

servidores = int(input("¿cuántos servidores desea simular?: "))
procesos = int(input("¿cuántos procesos por servidor?: "))

for i in range(1, servidores + 1):
    print(f"\nservidor #{i}:")
    for j in range(1, procesos + 1):
        print(f"  cargando proceso {j}...")