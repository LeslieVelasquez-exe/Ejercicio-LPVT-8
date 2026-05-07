#Leslie Pamela Velásquez Tzarax (29)

#---------------------------------------------------------------------------------
#Sección de nombre a color
import pyfiglet #Se importa
from rich.console import Console #Se importa los emojis
from colorama import init, Fore, Back, Style #Se importa
init() #Se inicia
console = Console() #Se inicia
nombre = pyfiglet.figlet_format("Leslie 29") #Mi nombre y clave
print(Fore.LIGHTGREEN_EX + nombre) #Se imprime mi nombre y clave
print("-------------------------------------------" + Style.RESET_ALL) #Se imprime un separador
#---------------------------------------------------------------------------------

#Lista donde se van a guardar los libros
inventario = []

#Mensaje de bienvenida
print("------------- 🪚 Sistema de Gestión de Ferretería -------------")

#Bucle infinito
while True: 
    #se muestra el menú
    print("1. Agregar un producto ⚙️✅.")
    print("2. Eliminar un producto ⚙️❌.")
    print("3. Mostrar inventario ⚙️.")
    print("4. Salir.")

    #Pedimos la opción
    op = int(input("⚙️❓ Seleccione una opción:"))

    #opción 1
    if op == 1:
        producto = input("Ingrese el nombre del producto para agregar: ").strip()
        inventario.append(producto)
        print("✅ El producto fue añadido correctamente.")
    #opción 2
    elif op == 2:
        producto = input("Ingrese el nombre del producto para eliminar: ").strip()
        #Si el producto se encuentra en el inventario
        if producto in inventario:
            inventario.remove(producto)
            print("⚙️🚮 El producto fue eliminado correctamente.")
        else: 
            print("❌⚙️❓ ERROR: El producto no se encuentra en el inventario.")
    #opción 3
    elif op == 3:
        #si está vacío
        if len(inventario) == 0:
            print("⚙️❓ El inventario está vacío.")
        #si no
        else: print("\n ⚙️ Inventario de productos: ")
        for i, producto in enumerate(inventario, start=1):
            print("✳️", i, ". ", producto)
    #OPción 4
    elif op == 4:
        print("Saliendo del programa...")
        break
    else:
        print("❓❌ERROR: Opción Inválida.")

#Sección de Emoji
#---------------------------------------------------------------------------------
console.print("👻 [bold cyan]Nombre:[/bold cyan] Leslie")
console.print("🐊 [green]Clave:[/green] 29")