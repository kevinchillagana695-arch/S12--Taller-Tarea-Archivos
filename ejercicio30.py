#TAREA
#30. CRUD completo en Python usando archivos (formato .txt), listas y un menú interactivo con input ().
#Este CRUD permite:
#	Crear personas
#	Leer o listar todas
#	Actualizar por índice
#	Eliminar por índice
#	Guardar en archivo personas.txt

archivo='persona.txt'
lista=[]

def Crear_personas():
    print(" \n=== Crear personas ===")
    nombre=input("Ingrese el nombre:")
    edad=input("Ingrese su edad:")
    cedula=input("Ingrese su cedula:")

    if nombre=="" or edad=="" or cedula=="":
        print(" No se permiten campos vacios.")
        return
    
    persona=f"{nombre}//{edad}//{cedula}"
    lista.append(persona)
    print(" Persona agregada a la lista.")

    with open(archivo,'a') as file:
        file.write(persona+"\n")

def Leer_o_listar_todas():
    print(" \n=== Leer o listar todas ===")
    try:
        with open(archivo,'r') as file:
            leer=file.readlines()
            for linea in leer:
                print(linea.strip())
    except FileNotFoundError:
        print("El archivo no se a creado...")

def Actualizar_por_indice():
    print(" \n=== Actualizar por índice ===")
    if len(lista) == 0:
        print("No hay personas para actualizar.")
        return

    for i in range(len(lista)):
        print(i, lista[i])

    indice = int(input("Ingrese el índice a actualizar: "))

    if indice < 0 or indice >= len(lista):
        print("Índice fuera de rango.")
        return

    nombre = input("Nuevo nombre: ")
    edad = input("Nueva edad: ")
    cedula = input("Nueva cedula: ")

    if nombre=="" or edad=="" or cedula=="":
        print("No se permiten campos vacios.")
        return

    lista[indice] = f"{nombre}//{edad}//{cedula}"
    print("Persona actualizada correctamente.")

def Eliminar_por_indice():
    print(" \n=== Eliminar por índice ===")
    if len(lista) == 0:
        print("No hay personas para eliminar.")
        return
    
    indice = int(input("Ingrese el índice a eliminar: "))

    if indice < 0 or indice >= len(lista):
        print("Índice fuera de rango.")
        return
    
    lista.pop(indice)
    print("Persona eliminada..")

def Guardar_en_archivo_personas_txt():
    print(" \n=== Guardar en archivo personas.txt ===")
    with open(archivo,'w') as file:
        for persona in lista:
            file.write(persona+"\n")
    print("Datos guardados correctamente en el archivo.")

def menu():
    while True:
        print("### Menu ###")
        print("1.Crear personas")
        print("2.Leer o listar todas")
        print("3.Actualizar por índice")
        print("4.Eliminar por índice")
        print("5.Guardar en archivo personas.txt")
        print("6.Salirr")
        opcion=int(input("Ingrese una opcion:"))
        match opcion:
            case 1:
                Crear_personas()
            case 2:
                Leer_o_listar_todas()
            case 3:
                Actualizar_por_indice()
            case 4:
                Eliminar_por_indice()
            case 5:
                Guardar_en_archivo_personas_txt()
            case 6:
                print("Saliendo del programa...")
                break
            case _:
                print("Ingrese una opcion valida...")
                break    

menu()



























