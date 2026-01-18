#TAREA
#28. Abrir un archivo y leerlo línea por línea con while

with open("archivo2.txt", "r") as archivo:
    linea=archivo.read()
    while linea:
        print(linea.strip())
        linea = archivo.readline()


