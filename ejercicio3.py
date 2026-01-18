#PARTE 1: ARCHIVOS
#Nivel Básico
#3. Crear un archivo solo si no existe (modo 'x')
#Intenta crear registro.txt, si ya existe, muestra un mensaje de error.

try:
    with open('registro.txt','x') as archivo:
        archivo.write("Este archivo usa el modo x para crearse,es único.")
except FileExistsError:
    print("El archivo ya existe")

