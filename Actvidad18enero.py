
#-----------------------UNIVERSIDAD TÉCNICA PARTICULAR DE LOJA-----------------
#Estudiante:Jhonatan Javier Chuquirima Sarango

#------------------------------Problematica-----------------------------------
#Una empresa ofrece charlas en diversas áreas, como Marketing, Finanzas, Liderazgo,
#Superación y Redes Sociales. Actualmente, la gestión de inscripciones y el control
# de cupos se realizan manualmente, lo que genera dificultades en la organización y
# seguimiento de los inscritos




ARCHIVO = "inscripciones_charlas.txt"

charlas = {

    "Marketing": 5,
    "Finanzas": 3,
    "Liderazgo": 3,
    "Superación": 4,
    "Redes Sociales": 3
}


# ---------- FUNCIONES ----------
def mostrar_charlas():
    print("\nCharlas disponibles:")
    for i, (charla, cupos) in enumerate(charlas.items(), start=1):
        print(f"{i}. {charla} - Cupos: {cupos}")


def obtener_nombre():
    nombre = input("Porfavor ingrese su nombre: ").strip()
    if nombre == "":
        print("El nombre no puede estar vacío.")
        return obtener_nombre()  # recursividad
    return nombre


def obtener_correo():
    correo = input("Ingrese su correo: ").strip()
    if correo == "":
        print("El correo no puede estar vacío.")
        return obtener_correo()  # recursividad
    return correo


def seleccionar_charla():
    try:
        opcion = int(input("Seleccione la charla a inscribir (número): "))
        if opcion < 1 or opcion > len(charlas):
            raise ValueError
        return list(charlas.keys())[opcion - 1]
    except ValueError:
        print("Opción inválida.")
        return seleccionar_charla()


def guardar_inscripcion(nombre, correo, charla):
    with open(ARCHIVO, "a", encoding="utf-8") as f:
        f.write(f"{nombre},{correo},{charla}\n")


def leer_inscripciones():
    try:
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            lineas = f.readlines()
            if not lineas:
                print("\nNo hay inscripciones registradas.")
            else:
                print("\nInscripciones:")
                for linea in lineas:
                    nombre, correo, charla = linea.strip().split(",")
                    print(f"Nombre: {nombre} | Correo: {correo} | Charla: {charla}")
    except FileNotFoundError:
        print("\nNo hay inscripciones aún.")


# ---------- MENÚ ----------
def menu():
    while True:
        print("\n=== INSCRIPCIONES ===")
        print("1. Inscribirse a una charla")
        print("2. Consultar inscripciones")
        print("3. Salir del sistema")

        try:
            opcion = int(input("Seleccione una opción: "))

            if opcion == 1:
                nombre = obtener_nombre()
                correo = obtener_correo()
                mostrar_charlas()
                charla = seleccionar_charla()

                if charlas[charla] > 0:
                    charlas[charla] -= 1
                    guardar_inscripcion(nombre, correo, charla)
                    print(f"\nInscripción confirmada en {charla}")
                else:
                    print("\nNo hay cupos disponibles.")

            elif opcion == 2:
                leer_inscripciones()

            elif opcion == 3:
                print("\n👋 Saliendo del sistema...")
                break

            else:
                print("Opción inválida.")

        except ValueError:
            print("Ingrese un número válido porfavor.")


# ---------- EJECUCIÓN ----------
menu()