#CADPO
import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("CARLOS")
print(Fore.RED + titulo + Style.RESET_ALL)

#SALUDO2
def saludo(nombre):
    print('Hola ' + nombre )

saludo('Carlos')
saludo('Pedro')