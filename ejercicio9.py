#9. Escribir una lista de nombres en un archivo
#Escribe una lista de nombres en nombres.txt, uno por línea.
nombres=['kevin','Pablo','Ana']
with open('nombres2.txt','w',encoding="utf8") as archivo:
    for nombre in nombres:
        archivo.write(nombre+"\n")