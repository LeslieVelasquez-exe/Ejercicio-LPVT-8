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
libros = []

#Mensaje de bienvenida
print("📚 -------------- Gestor de Biblioteca ------------------------")

#bucle infinito
while True: 
    #se muestra el menú
    print("1. Agregar un libro 📗.")
    print("2. Eliminar un libro 📕.")
    print("3. Mostrar catálogo de libros 📚.")
    print("4. Salir.")

    #Pedimos la opción
    op = int(input("📘❓ Seleccione una opción:"))

    #opción 1
    if op == 1:
        libro = input("Ingrese el nombre del libro para agregar: ").strip()
        libros.append(libro)
        print("✅ El libro fue añadido correctamente.")
    #opción 2
    elif op == 2:
        libro= input("Ingrese el nombre del libro para eliminar: ").strip()
        #Si el libro se encuentra en el catálogo
        if libro in libros:
            libros.remove(libro)
            print("📕🚮 El libro fue eliminado correctamente.")
        else: 
            print("❌📕❓ ERROR: El libro no se encuentr en el catálogo.")
    #opción 3
    elif op == 3:
        #si está vacío
        if len(libros) == 0:
            print("📘❓ El catálogo está vacío.")
        #si no
        else: print("\n 📚 Catálogo de libros: ")
        for i, libro in enumerate(libros, start=1):
            print("✳️", i, ". ", libro)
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
