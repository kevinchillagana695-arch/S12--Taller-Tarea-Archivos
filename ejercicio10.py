#10. Leer los nombres desde el archivo y mostrarlos en mayúsculas

with open('nombres2.txt','r') as archivo:
    for linea in archivo:
        print(linea.strip().upper())