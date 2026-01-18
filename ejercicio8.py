#Nivel Intermedio
#8. Leer un archivo y mostrar solo las líneas que contienen una palabra clave
#Imprime solo las líneas que contengan "Hola".

with open('saludo.txt','r') as archivo:
    for linea in archivo:
        if "Feliz navidad" in linea:
            print(linea.strip())








