#CADPO
import pyfiglet
from colorama import init, Fore, Back, Style

init()
titulo = pyfiglet.figlet_format("CARLOS")
print(Fore.RED + titulo + Style.RESET_ALL)

#AREA DEL CIRCULO
def AreaCirculo(radio):
    pi = 3.1415
    return pi*radio**2

#VOLUMEN DEL CILINDRO
def CilindroVolumen(radio, alto):
    return AreaCirculo(radio)*alto

print(CilindroVolumen(3,5))