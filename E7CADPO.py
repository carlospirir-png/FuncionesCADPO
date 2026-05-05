#CADPO
import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("CARLOS")
print(Fore.RED + titulo + Style.RESET_ALL)


#NUMEROS REGRESADOS CON SUS CUADRADOS
def cuadrado(numeros):
    lista = []
    for i in numeros:
        lista.append(i**2)
    return lista

print(cuadrado([1, 2, 3, 4, 5]))
