#18: Escribir múltiples líneas hasta que el usuario escriba "salir"
#Permite ingresar varias líneas y las guarda en mensajes.txt, hasta que se escriba "salir".

while True:
    linea=input("Ingrse la fase:")
    
    if linea=="Salir":
        break

    with open('mensaje.txt','a') as archivo:
        archivo.write(linea+"\n")
    
    




