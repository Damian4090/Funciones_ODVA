# Función Factorial
# ODVA

from colorama import init, Fore, Back, Style

import pyfiglet
titulo = pyfiglet.figlet_format("Damian")
print(Fore.BLUE + titulo + Style.RESET_ALL)

# Definimos la función que calcula el factorial de un entero
def factorial(numero):
    tmp = 1
    for i in range(numero):
        tmp *= i+1
        return tmp

# Llamamos la función
print(factorial(4))
print(factorial(20))