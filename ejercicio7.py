#Nivel Intermedio
#7. Leer un archivo y contar cuántas veces aparece una palabra
#Cuenta cuántas veces aparece la palabra "Python".
contador=0
with open('saludo.txt','r') as archivo:
    for linea in archivo:
        contador+=linea.count("archivo")
print("La palabra aparece ",contador)











