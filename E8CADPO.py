#CADPO
import math
import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("CARLOS")
print(Fore.RED + titulo + Style.RESET_ALL)

#MEDIA, VARIANZA Y DESVIACION TIPICA
def estadisticas(lista):
    n = len(lista)
    if n == 0:
        return {
            "media": None, "varianza": None, "desviacion_tipica": None
               }

    media = sum(lista) / n
    varianza = sum((x - media) ** 2 for x in lista) / n
    desviacion_tipica = math.sqrt(varianza)
    return {
        "media": media,
        "varianza": varianza,
        "desviacion_tipica": desviacion_tipica
    }

datos = [1, 2, 3, 4, 5]
resultado = estadisticas(datos)
print(resultado)