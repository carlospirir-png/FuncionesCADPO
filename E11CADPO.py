#CADPO
import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("CARLOS")
print(Fore.RED + titulo + Style.RESET_ALL)

#CONTAR PALABRAS CONFORME LISTAS
def contarpalabra(texto):

    texto = texto.split()
    palabras = {}
    for i in texto:
        if i in palabras:
            palabras[i] += 1
        else:
            palabras[i] = 1
    return palabras

def most_repeated(palabras):
    max_word = ''
    max_freq = 0
    for word, freq in palabras.items():
        if freq > max_freq:
            max_word = word
            max_freq = freq
    return max_word, max_freq

texto = 'Como quieres que te quiera si el que quiero que me quiera no me quiere como quiero que me quiera'
print(contarpalabra(texto))
print(most_repeated(contarpalabra(texto)))