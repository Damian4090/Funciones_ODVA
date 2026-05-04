# Función Saludo
# ODVA

from colorama import init, Fore, Back, Style


# Importacion para Titulo
import pyfiglet
titulo = pyfiglet.figlet_format("Damian")
print(Fore.BLUE + titulo + Style.RESET_ALL)


# Definimos la función para Saludar
def saludo():
    print("¡Hola Amiga!")

# Llamamos la función
saludo()