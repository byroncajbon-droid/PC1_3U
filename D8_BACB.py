import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("Byron")
print(Fore.CYAN + titulo + Style.RESET_ALL)
init()
print(Fore.BLUE + "Texto en color azul")
#Diccionario en Python
#Byron Bolaj

carrito_compra = {}
continuar = True
while continuar:
    item = input('😁Introduce un artículo: ')
    precio = float(input('Introduce el precio de ' + item + ' : ') )
    carrito_compra[item] = precio
    continuar = input('¿🤗Quieres añadir artículos a la lista (Si/No)? ') == "Si"
    coste = 0
print('👍Lista de la compra' )
for item, precio in carrito_compra.items():
    print(item, '\t', precio)
    coste += precio
print('😜Coste total: ', coste)