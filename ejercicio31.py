#TAREA
#31.	CRUD completo en Python usando archivos y diccionarios y un menú interactivo. Luego intégralo a un login. 
#Nota: no te olvides de realizar controles y validaciones.

# SISTEMA DE GESTIÓN DE PAQUETES TURÍSTICOS
archivo = "paquetes.txt"
paquetes = {
    1: {"destino": "Viaje a Cancún con hotel todo incluido ", "precio": 2300},
    2: {"destino": "• Viaje a Machu Picchu con guía turístico  ", "precio": 1450},
    3: {"destino": "• Viaje a París con city tour  ", "precio": 2800}
}

def registrar_paquete():
    cliente = input("Ingrese su nombre:")
    print("Selecione un paquete:")
    for k, v in paquetes.items():
        print(f"{k}.{v['destino']} - ${v['precio']}")

    opcion = int(input("Seleccionar un paquete:"))
    if opcion not in paquetes:
        print("Opcion inválida\n")
        return

    precio = paquetes[opcion]['precio']
    codigo = f"R{opcion}{precio}"

    reserva = {
        "Codigo": codigo,
        "cliente": cliente,
        "destino": paquetes[opcion]['destino'],
        "precio": precio
    }

    with open(archivo, 'a') as file:
        file.write(str(reserva) + "\n")

    print("\nLa reserva se ha registrado correctamente")
    print(f"Codigó de reserva:{codigo}\n")


def listar_reserva():
    try:
        with open(archivo, "r") as file:
            reservas = file.readlines()

        if not reservas:
            print("No existe reservas registradas.")
            return

        print("\nListas de reservas\n")
        for r in reservas:
            reserva = eval(r)          
            print(reserva)

    except FileNotFoundError:
        print("no se rgistro reservas.")


def consultar_reserva():
    try:
        with open(archivo, "r") as file:
            reservas = file.readlines()

        if not reservas:
            print("No existe reservas registradas.")
            return

        print("\nReserva por codigo\n")
        codigo = input("Ingrese el codigo de la reserva\n")

        for r in reservas:
            reserva = eval(r)

            if reserva["Codigo"] == codigo:   
                print("\nDetalle de la reserva")
                for k, v in reserva.items():
                    print(f"{k}:{v}")
                print()
                return

        print("Código de reserva no encontado")

    except FileNotFoundError:
        print("No exinten reservas registrada.")

def login():
    while True:
        nombre=input("Ingrese su usuario:")
        clave=input("Ingrese su contraseña:")
        if nombre=="Kevin" and clave=="12345":
            print("\nCredenciales Correctas\n")
            break
        else:
            print("\nCredenciales incorectas intente otra vez\n")



def menu():
    while True:
        print( "=== Menú ===")
        print("1.Registrar paquete turístico")
        print("2.Visualizar todos los paquetes registrados")
        print("3.Consultar un paquete por código")
        print("4.Salir del sistema")

        opcion = int(input("Ingrese una opcion:"))

        if opcion == 1:
            print("\n===Registrar paquete turístico ===")
            registrar_paquete()
        elif opcion == 2:
            print("\n===Visualizar todos los paquetes registrados ===")
            listar_reserva()
        elif opcion == 3:
            print("\n===Consultar un paquete por código ===")
            consultar_reserva()
        elif opcion == 4:
            print("\n===Salir del sistema ===")
            break   
        else:
            print("n===Ingrese una opcion válida ===")
            
login()
menu()




















