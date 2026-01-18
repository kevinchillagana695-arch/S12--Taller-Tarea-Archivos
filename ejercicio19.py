#19: Leer un archivo cuyo nombre lo da el usuario
#Solicita el nombre de un archivo y muestra su contenido línea por línea.

archivo=input("Ingrese el nombre del archivo:")

with open(archivo,'r') as file:
    for linea in file:
        print(linea.strip())
