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

#Se define loa función
def calcular_pago_total(hora, tarifa) :
    total = hora * tarifa #Se realiza la multiplicación
    return total #SE devuelve el resultado

#Solicitamos la cantidad de horas
hora = float(input("🕜 Ingrese la cantidad de horas trabajadas: "))

#Solicitamos la tarifa
tarifa = float(input("💰 Ingrese la tarifa por hora: "))

#Llamamos a la función
pago_total = calcular_pago_total(hora, tarifa)

#Imprimimos el resultado del pago total
print("💸 El pago total es de: Q. ", pago_total)

#Sección de Emoji
#---------------------------------------------------------------------------------
console.print("👻 [bold cyan]Nombre:[/bold cyan] Leslie")
console.print("🐊 [green]Clave:[/green] 29")