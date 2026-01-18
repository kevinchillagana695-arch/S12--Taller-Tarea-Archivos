#16. Copiar el contenido de un archivo a otro
#Copia todo el contenido de datos.txt a un nuevo archivo llamado copia_datos.txt.

with open('datos.txt','r') as archivo_original:
    with open('copia_datos.txt','w') as archivo_destino:
        for linea in archivo_original:
            archivo_destino.write(linea)
print("Archivo copiado exitosamente..")










