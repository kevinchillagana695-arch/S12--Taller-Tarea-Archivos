#13. Contar cuántas líneas tiene un archivo
#Cuenta cuántas líneas tiene el archivo datos.txt.
with open('datos.txt ','r') as archivo:
    linea=archivo.readlines()
    print("El archivo tiene ",len(linea)," líneas")
        