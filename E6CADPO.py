#CADPO
import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("CARLOS")
print(Fore.RED + titulo + Style.RESET_ALL)

#CALCULOS DE ESTADISTICA
def estadisticas(numeros):
    n = len(numeros)
    if n == 0:
        raise ValueError("La lista no puede estar vacía")

    media = sum(numeros) / n

    return { "media": media }

todo = estadisticas([1, 2, 3])
print(todo)