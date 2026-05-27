import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("Byron")
print(Fore.CYAN + titulo + Style.RESET_ALL)
init()
print(Fore.BLUE + "Texto en color azul")
#Diccionario en Python
#Byron Bolaj

# Este programa permite registrar nombres de empleados junto con sus cargos,
# utilizando un diccionario en Python y mostrando la lista final.
# Se define una funcion llamada 'registro_empleados'
def registro_empleados():
    # Creamos un diccionario vacio para guardar los datos de los empleados
    empleados = {} 
    # Solicitamos al usuario cuántos empleados desea registrar
    cantidad = int(input("¿🤨Cuántos empleados desea registrar? "))
    # Iniciamos un bucle que se repetirá la cantidad de veces que indicó el usuario
    for i in range(cantidad):
        print(f"😁\nRegistro del empleado #{i + 1}")
        # Solicitamos el nombre del empleado
        nombre = input("Ingrese el nombre del empleado: ")
        # Solicitamos el cargo que desempeña
        cargo = input("🤗Ingrese el cargo del empleado: ")
        # Agregamos al diccionario usando el nombre como clave y el cargo como valor
        empleados [nombre] = cargo

    # Mostramos el listado completo de empleados con sus cargos
    print("😁\n Listado de Empleados Registrados: ")
    for nombre, cargo in empleados.items(): # Recorremos cada par clave-valor del diccionario
        print(f"- {nombre}: {cargo}")

registro_empleados() 