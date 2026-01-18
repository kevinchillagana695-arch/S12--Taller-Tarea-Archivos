#PARTE 1: ARCHIVOS
#Nivel Básico
#1. Crear un archivo de texto y escribir varias líneas
#Escribe 3 líneas en un archivo llamado saludo.txt.

"""with open('saludo.txt','w') as archivo:
    archivo.write("Hola Clase\n")
    archivo.write("de algoritmos\n")
    archivo.write("Feliz navidad\n")
    print("Archivo creado exitosamente")"""

with open('saludo2.txt','w') as archivo:
    archivo.writelines(["Hola clase\n","Este el el mensaje dos\n","con la funcion\n","writelines\n","Felis navidad\n"])


