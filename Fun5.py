# Función Areá de un Circulo
# ODVA

from colorama import init, Fore, Back, Style

import pyfiglet
titulo = pyfiglet.figlet_format("Damian")
print(Fore.BLUE + titulo + Style.RESET_ALL)

# Definimos la función para el areá del
def area(radio):
    pi = 3.1415
    return pi*radio**2

def volumen(radio, altura):
    return area(radio)*altura

print(volumen(3,5))