# Función Lista
# ODVA

from colorama import init, Fore, Back, Style

import pyfiglet
titulo = pyfiglet.figlet_format("Damian")
print(Fore.BLUE + titulo + Style.RESET_ALL)

# Definimos la función para devolver la lista con sus cuadros
def cuadro(muestra):
    list = []
    for i in muestra:
        list.append(i**2)
    return list

# Llamamos la función
print(cuadro([1, 2, 3, 4, 5]))
print(cuadro([2.3, 5.7, 6.8, 9.7, 12.1, 15.6]))