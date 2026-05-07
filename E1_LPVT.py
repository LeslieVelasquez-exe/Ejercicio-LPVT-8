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
def calcular_horas_trabajadas(Lunes, Martes, Miércoles, Jueves, Viernes) :
    #Se suma las horas diarias y se guarda en la variable total
    total = Lunes + Martes + Miércoles + Jueves + Viernes
    return total #Se devuelve el resultado

#Se solicita las horas trabajadas por cada día de Lunes a Viernes
Lunes = float(input("🐊Ingrese la cantidad de horas trabajadas el día Lunes: "))
Martes = float(input("🥥Ingrese la cantidad de horas trabajadas el día Martes: "))
Miércoles = float(input("🥭Ingrese la cantidad de horas trabajadas el día Miércoles: "))
Jueves = float(input("🌴Ingrese la cantidad de horas trabajadas el día Jueves: "))
Viernes = float(input("🍿Ingrese la cantidad de horas trabajadas el día Viernes: "))

#Llamamos a la función
total_por_semana = calcular_horas_trabajadas(Lunes, Martes, Miércoles, Jueves, Viernes)

#Imprimimos el total de horas trabajdas
print("Total de horas trabajadas a la semana: ", total_por_semana)

#Sección de Emoji
#---------------------------------------------------------------------------------
console.print("👻 [bold cyan]Nombre:[/bold cyan] Leslie")
console.print("🐊 [green]Clave:[/green] 29")