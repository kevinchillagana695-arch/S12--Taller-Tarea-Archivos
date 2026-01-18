#TAREA
#27. Abrir una archivo y leerlo desde otra ruta

with open("C:/Users/Kevin/OneDrive - Escuela Politécnica Nacional/Escritorio/taller estu/archivo2.txt","r") as archivo:
    for linea in archivo:
        print(linea.strip())
