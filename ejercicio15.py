#15. Buscar una palabra clave en el archivo
#Imprime solo las líneas que contienen la palabra "línea".

with open('datos.txt', 'r', encoding='utf-8') as archivo:
    for l in archivo:
        if "linea" in l:
            print(l.strip())



