import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("Byron")
print(Fore.CYAN + titulo + Style.RESET_ALL)
init()
print(Fore.BLUE + "Texto en color azul")
#Diccionario en Python
#Byron Bolaj

# Este programa permite gestionar un inventario de productos tecnológicos
# utilizando diccionarios para almacenar el nombre, cantidad y precio de cada producto.
# Definimos una función para organizar el código
def inventario_productos(): 
    # Creamos un diccionario vacio donde almacenaremos los productos
    inventario = {}
    # Solicitamos al usuario cuántos productos desea ingresar
    cantidad = int(input("¿✌️Cuántos productos tecnológicos desea registrar? "))
    # Iniciamos un bucle para registrar los datos de cada producto
    for i in range(cantidad):
        print(f"😉\nRegistro del producto #{i + 1}") # Mostramos el número del producto a registrar
        # Solicitamos el nombre del producto
        nombre = input("🙂‍↕️Ingrese el nombre del producto: ")
        # Solicitamos la cantidad en stock
        stock = int(input("🙃Ingrese la cantidad disponible: "))
        # Solicitamos el precio del producto
        precio = float(input("😉Ingrese el precio por unidad (Q) : "))
        # Guardamos la información del producto como un diccionario anidado
        inventario[nombre] = {"stock": stock, "precio": precio}
    # Mostramos el inventario completo
    print("👻\nInventario de productos tecnológicos:")
    for producto, datos in inventario.items(): # Recorremos el diccionario
        # 'producto' es la clave, 'datos' es un subdiccionario con stock y precio
        print(f"- {producto}: {datos['stock']} unidades disponibles, Q{datos['precio' ]:.2f} cada una")
# Llamamos a la funcion para ejecutar el programa
inventario_productos()
