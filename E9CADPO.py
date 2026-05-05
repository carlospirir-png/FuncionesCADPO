#CADPO
import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("CARLOS")
print(Fore.RED + titulo + Style.RESET_ALL)

#CALCULAMOS EL MAXIMO COMUN DIVISOR
def mcd(n, m):
    resta = 0
    while(m > 0):
        resta = m
        m = n % m
        n = resta
    return n

#CALCULAMOS EL MINIMO COMUN MULTIPLO
def mcm(n, m):
    if n > m:
        mayorq = n
    else:
        mayorq = m
    while (mayorq % n != 0) or (mayorq % m != 0):
        mayorq += 1
    return mayorq

print(mcd(24,36))
print(mcm(24,36))