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

#Se define la función
def unir_proyectos(Proyecto1, Proyecto2, Proyecto3) :
    resultado = Proyecto1 + " | " + Proyecto2 + " | " + Proyecto3 #Se separa con "|"
    return resultado #Se devuelve los mproyectos concatenados

#Solicitamos los nombres de los proyectos
Proyecto1 = input("🐊Nombre del proyecto 1: ")
Proyecto2 = input("⛄Nombre del proyecto 2: ")
Proyecto3 = input("🧸Nombre del proyecto 3: ")

#Llamamos a la función
lista = unir_proyectos(Proyecto1, Proyecto2, Proyecto3)

#Imprimimos la lista de proyectos
print("❇️Proyectos activos actualmente: ", lista)

#Sección de Emoji
#---------------------------------------------------------------------------------
console.print("👻 [bold cyan]Nombre:[/bold cyan] Leslie")
console.print("🐊 [green]Clave:[/green] 29")