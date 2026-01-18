#17: Crear un archivo con nombre personalizado
#Pídele al usuario un nombre para el archivo y una línea de texto, y guárdala.

archivo=input("Ingrese el nombre del archivo:")
linea=input("Ingrese el texto:")

with open(archivo,'w') as file:
    file.write(linea)
    








