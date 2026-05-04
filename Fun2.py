# Función Cadena
# ODVA

from colorama import init, Fore, Back, Style

import pyfiglet
titulo = pyfiglet.figlet_format("Damian")
print(Fore.BLUE + titulo + Style.RESET_ALL)

# Definimos la función para saludar
def saludo_persona(nombre):
    print(f"Hola ", nombre)

# Llamamos la función
saludo_persona("Damian")