#PARTE 1: ARCHIVOS
#Nivel Básico
#4.Contar cuántas líneas tiene un archivo
#Cuenta las líneas del archivo saludo.txt.
with open('saludo.txt','r') as archivo:
    lineas=archivo.readlines()
    print("El numero de lineas es :",len(lineas))

