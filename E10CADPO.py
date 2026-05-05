#CADPO
import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("CARLOS")
print(Fore.RED + titulo + Style.RESET_ALL)

#SISTEMA DE DECIMAL A BINARIO
def decimalAbinario(n):
    if n == 0:
        return "0"

    binario = ""
    while n > 0:
        residuo = n % 2
        binario = str(residuo) + binario
        n = n // 2

    return binario

#SISTEMA BINARIO A DECIMAL
def binarioAdecimal(binario):
    decimal = 0
    longitud = len(binario)

    for i in range(longitud):
        bit = int(binario[i])
        potencia = longitud - i - 1
        decimal += bit * (2 ** potencia)

    return decimal

print(decimalAbinario(100))
print(binarioAdecimal("1011"))

