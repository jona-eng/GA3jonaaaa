import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Jonathan")


print(Fore.BLUE + titulo + Style.RESET_ALL)

print(Fore.RED + "Texto en color rojo")

#---------------------------------------------------------------

numero = int(input("introduce un número entero positivo: "))
for i in range(numero, -1, -1):
    print(i, end=", ")