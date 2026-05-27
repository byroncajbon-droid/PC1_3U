import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("Byron")
print(Fore.CYAN + titulo + Style.RESET_ALL)
init()
print(Fore.BLUE + "Texto en color azul")
#Diccionario en Python
#Byron Bolaj

frutas = {'Plátano' : 1.35, 'Manzana' : 0.8, 'Pera' : 0.85, 'Naranja' : 0.7}
fruta = input('¿😎Que fruta quieres? ') . title()
kg = float(input('¿😜Cuantos kilos? '))
if fruta in frutas:
    print(kg, 'kilos de', fruta, 'valen Q.', frutas[fruta]*kg)
else:
    print("🤷‍♀️Lo siento, la fruta", fruta, "no está disponible.")