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
def mostrar_tareas(tarea1, tarea2, tarea3, tarea4) :
    #Se une cada tarea
    tareas = "📚 Tareas asignadas: ✏️ \n📖*" + tarea1 + "\n📖*" + tarea2 + "\n📖*" + tarea3 + "\n📖*" + tarea4
    return tareas

#Solicitamos el ingreso de las tareas
tarea1 = input("✏️ Ingrese la tarea 1 : ")
tarea2 = input("🖋️ Ingrese la tarea 2 : ")
tarea3 = input("🖊️ Ingrese la tarea 3 : ")
tarea4 = input("🖌️ Ingrese la tarea 4 : ")

#Llamamos la función
lista = mostrar_tareas(tarea1, tarea2, tarea3, tarea4)

#Imprimimos el resultado
print("📚 Las tareas son las siguientes: ✏️\n" + lista)

#Sección de Emoji
#---------------------------------------------------------------------------------
console.print("👻 [bold cyan]Nombre:[/bold cyan] Leslie")
console.print("🐊 [green]Clave:[/green] 29")