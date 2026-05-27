import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("Byron")
print(Fore.CYAN + titulo + Style.RESET_ALL)
init()
print(Fore.BLUE + "Texto en color azul")
#Diccionario en Python
#Byron Bolaj

curso = {'😒Matemáticas' : 6, '🤨Física' : 4, 
         '😉Química' : 5, '👍Analísis': 10, '🤪Tecnología': 10}
total_creditos = 0
for asignatura, creditos in curso.items():
    print(asignatura, 'tiene', creditos, 'créditos')
    total_creditos += creditos
print('🙂‍↕️Número total de créditos del curso: ', total_creditos)