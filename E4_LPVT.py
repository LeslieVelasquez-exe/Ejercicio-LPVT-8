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
def generador_de_correo(nombre, apellido, dominio) :  #Formato: nombre.apellido@dominio
    #Se pasa todo a minúsuculas con .lower()
    correo = nombre.lower() + "." + apellido.lower() + "@" + dominio.lower()
    return correo #Devuelve el correo construido

#Solicitamos el ingreso del nombre
nombre = input("🆎 Ingrese su nombre: ")
#Solicitamos el ingreso del apellido
apellido = input("🔤 Ingrese su apellido: ")
#Solicitamos el ingreso del dominio
dominio = input("🏢 Ingrese el dominio a usar: ")

#Creamos el correo con la función
correo_completo = generador_de_correo(nombre, apellido, dominio)

#Imprimimos el resultado final
print("✅ El correo ha sido creado correctamente.")
print("📧 Su correo es: ", correo_completo)

#Sección de Emoji
#---------------------------------------------------------------------------------
console.print("👻 [bold cyan]Nombre:[/bold cyan] Leslie")
console.print("🐊 [green]Clave:[/green] 29")