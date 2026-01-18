#12. Leer e imprimir el contenido del archivo línea por línea
#Lee el archivo datos.txt e imprime cada línea sin saltos de línea dobles.

with open('datos.txt ','r') as archivo:
    for linea in archivo:
        print(linea.strip())
