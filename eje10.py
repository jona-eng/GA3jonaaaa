import pyfiglet
from colorama import init, Fore, Back, Style

init()

titulo = pyfiglet.figlet_format("Jonathan")


print(Fore.BLUE + titulo + Style.RESET_ALL)

print(Fore.RED + "Texto en color rojo")

#------------------------------------------------------------------------

amount = float(input("¿cantidad a invertir? "))
interest = float(input("¿interés porcentual anual? "))
years = int(input("¿años?"))
for i in range(years):
    amount *= 1 + interest / 100
    print("capital tras " + str(i+1) + " años: " + str(round(amount, 2)))