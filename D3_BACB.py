import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("Byron")
print(Fore.CYAN + titulo + Style.RESET_ALL)
init()
print(Fore.BLUE + "Texto en color azul")
#Diccionario en Python
#Byron Bolaj

nombre = input ('¿😉Como te llamas? ')
edad = input('¿🤗Cuantos anos tienes? ')
direccion = input('¿🤨Cual es tu direccion? ')
telefono = input('¿🤷‍♀️Cual es tu numero de teléfono? ')
clave = input('¿💕Cual es tu clave? ')
persona = {'nombre': nombre, 'edad': edad, 'direccion': direccion, 'telefono': telefono, 'clave': clave}

print(persona['nombre'], 'tiene', persona['edad'], 'anos, vive en', persona['direccion'], 
      'y su numero de telefono es', persona['telefono'], persona['clave'], 'tiene la clave', persona['clave'])
