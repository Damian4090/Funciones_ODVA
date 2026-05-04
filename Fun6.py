# Función Media
# ODVA

from colorama import init, Fore, Back, Style

import pyfiglet
titulo = pyfiglet.figlet_format("Damian")
print(Fore.BLUE + titulo + Style.RESET_ALL)


# Definimos la función para calcular la media
def media(muestra):
    return sum(muestra)/len(muestra)

# Llamamos la función
print(media([1, 2, 3, 4, 5]))
print(media([2.3, 5.7, 6.8, 9.7, 12.1, 15.6]))