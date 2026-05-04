# Función IVA
# ODVA

from colorama import init, Fore, Back, Style

import pyfiglet
titulo = pyfiglet.figlet_format("Damian")
print(Fore.BLUE + titulo + Style.RESET_ALL)

# Definimos la función para calcular el IVA
def factura(cantidad, iva=21):
    return cantidad + cantidad*iva/100

# Llamamos la función y la imprimimos
print(factura(1000,10))
print(factura(1000))
