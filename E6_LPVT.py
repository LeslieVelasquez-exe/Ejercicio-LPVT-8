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

#Lista donde se guardará el menú
menu = []

#Imrpimir mensaje de bienvenida
print("📄 Bienvenido al Menú del Restaurante\n")

#Utilizamos un bucle (while) hasta que se escoja la opción 4
while True:
    #Mostramos el menú
    print("1. Agregar un plato 🍽️✅")
    print("2. Eliminar un plato 🍽️❌")
    print("3. Mostrar el Menú actual 📄🍽️")
    print("4. Salir")

    #Solicitamos la opción
    op = int(input("❓ Escoja una opción: "))
    
    #Opción 1
    if op == 1:
        nuevo_plato = input("🔠 Ingrese el nombre del plato para agregar: ").strip()
        menu.append(nuevo_plato)
        print("✅ El plato ha sido añadido correctamente.")
    #Opción 2
    elif op == 2:
        eliminar_plato = input("🔠 Ingrese el nombre del plato para eliminar: ").strip()
        #Se comprueba si el plato existe
        if eliminar_plato in menu: #Si está en el menú
            menu.remove(eliminar_plato)
            print("🍽️🚮 El Plato ha sido eliminado correctamente.")
        #Si no está
        else:
            print("🍽️❓El plato no se ha encontrado dentro del menú.")
    #Opción 3
    elif op == 3:
        #Se comprueba si el menú está vacío
        if len(menu) == 0: #Si está vacío
            print("🍽️❌❓ El menú está vacío. Añada un plato para mostrar.")
        else:
            #Si sí hay platos
            print("\n----------------📄 Menú del Restaurante 🍽️---------------")
            for i, plato in enumerate(menu, start=1):
                print("✳️", i, ". ", plato)
    #Opción 4
    elif op == 4:
        print("Saliendo del programa... ")
        #Se detiene el bucle
        break
    else: #Si se selecciona otra opción
        print("❌ERROR: Opción inválida.")

#Sección de Emoji
#---------------------------------------------------------------------------------
console.print("👻 [bold cyan]Nombre:[/bold cyan] Leslie")
console.print("🐊 [green]Clave:[/green] 29")