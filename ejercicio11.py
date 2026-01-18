#11. Crear y escribir en un archivo

with open('datos.txt ','a') as archivo:
    archivo.writelines(["Hola mi nombre es\n","Kevin\n","y estudio en la EPN\n"])
    print("Archivo creado exitosamente...")