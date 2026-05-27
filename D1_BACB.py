import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("Byron")
print(Fore.CYAN + titulo + Style.RESET_ALL)
init()
print(Fore.BLUE + "Texto en color azul")
#Diccionario en Python
#Byron Bolaj

monedas = {'😶‍🌫️Euro': '€', 'Dolar':'$','Yen': '¥', 'Quetzal':'Q'}
moneda = input("😉Introduce una divisa: ")
print(monedas.get(moneda.title(), "😁La divisa no está."))