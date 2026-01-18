#TAREA
#21. Crear un Archivo
#Si se abre el archivo se le escribe contenido y se ejecuta nuevamente el script, se borra el contenido porque los sobreescribe.
"""
with open("archivo.txt", "w") as archivo:
    archivo.write("Hola\n")
    archivo.write("Buenas noches\n")

print("Archivo creado.")"""

#Borra el contenido porque los sobreescribe
with open("archivo.txt", "w") as archivo:
    archivo.write("Hola mi nombre es Kevin \n")
    archivo.write("Buenas noches\n")

print("Archivo modificado.")











