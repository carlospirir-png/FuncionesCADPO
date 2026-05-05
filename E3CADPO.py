#CADPO
#LIBRERIA DE MATH
import math
import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("CARLOS")
print(Fore.RED + titulo + Style.RESET_ALL)


def factorial(n):
    if n < 0:
        return "no se puede, es negativo"
    return math.factorial(n)

print(factorial(4))
print(factorial(5))