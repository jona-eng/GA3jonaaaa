import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Jonathan")


print(Fore.BLUE + titulo + Style.RESET_ALL)

print(Fore.RED + "Texto en color rojo")

#--------------------------------------------------

edad = int(input("¿cuántos años tienes? "))
for i in range(edad):
    print("has cumplido " + str(i+1) + " años")