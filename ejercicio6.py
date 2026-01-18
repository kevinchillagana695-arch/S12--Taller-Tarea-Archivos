#Nivel Intermedio
#6. Agregar texto a un archivo existente
#Agrega una línea nueva a saludo.txt sin borrar lo anterior.

with open('saludo.txt','a') as archivo:
    archivo.write("Agregar una linea al archivo existente.\n")





