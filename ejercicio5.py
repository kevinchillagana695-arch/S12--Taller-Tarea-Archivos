#PARTE 1: ARCHIVOS
#Nivel Básico
#5.Copiar el contenido de un archivo a otro

"""with open ('registro.txt','r') as archivo_original , open('copia_registro.txt','w') as archivo_destino:
    archivo_destino.write(archivo_original.read())"""

with open ('registro.txt','r') as archivo_original:
    with open ('copia_registro.txt','w') as archivo_destino:
        for linea in archivo_original:
            archivo_destino.write(linea)
print("Archivo copiado exitosamente..")