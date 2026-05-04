# función Diccionario
# ODVA

from colorama import init, Fore, Back, Style

import pyfiglet
titulo = pyfiglet.figlet_format("Damian")
print(Fore.BLUE + titulo + Style.RESET_ALL)

# Función que calcula los cuadrados de una lista de números.
def square(sample):
    list = []
    for i in sample:
        list.append(i**2)
    return list

# Función que calcula la media, varianza y desviación típica de una muestra de números.
def statistics(sample):
    stat = {}
    stat['media'] = sum(sample)/len(sample)
    stat['varianza'] = sum(square(sample))/len(sample)-stat['media']**2
    stat['desviacion tipica'] = stat['varianza']**0.5
    return stat

# Llamamos la Función
print(statistics([1, 2, 3, 4, 5]))
print(statistics([2.3, 5.7, 6.8, 9.7, 12.1, 15.6]))