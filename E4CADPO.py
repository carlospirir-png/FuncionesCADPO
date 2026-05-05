#CADPO
import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("CARLOS")
print(Fore.RED + titulo + Style.RESET_ALL)

#CALCULO DEL IVA AL 21%
def calcular_total(cantidad, iva=21):
    total = cantidad + (cantidad * iva / 100)
    return total


print(calcular_total(100))
