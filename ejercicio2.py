#PARTE 1: ARCHIVOS
#Nivel Básico
#2. Leer un archivo línea por línea
#Lee el archivo saludo.txt e imprime cada línea.

with open('saludo2.txt','r') as archivo:
    for linea in archivo:
        print(linea.strip())
