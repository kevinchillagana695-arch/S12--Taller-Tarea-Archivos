#20. Guardar una lista de nombres ingresados por el usuario
#Pide al usuario varios nombres y guárdalos en nombres.txt.

with open('nombres.txt', 'a') as archivo:
    while True:
        nombre = input("Ingrese un nombre : ")

        if nombre == "salir":
            break

        archivo.write(nombre + "\n")





