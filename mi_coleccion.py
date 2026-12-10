
import os
import pickle

ARCHIVO_TEXTO = "coleccion.txt"
ARCHIVO_BINARIO = "coleccion.bin"


# Crear los archivos si no existen
def crear_archivos():
    if not os.path.exists(ARCHIVO_TEXTO):
        with open(ARCHIVO_TEXTO, "w", encoding="utf-8"):
            pass

    if not os.path.exists(ARCHIVO_BINARIO):
        with open(ARCHIVO_BINARIO, "wb"):
            pass


# Leer las estadisticas del archivo binario
def leer_binario():
    try:
        with open(ARCHIVO_BINARIO, "rb") as archivo:
            datos = pickle.load(archivo)
            return datos

    except FileNotFoundError:
        print("No se encontro el archivo binario.")
        return {}

    except EOFError:
        return {}

    except (pickle.UnpicklingError, OSError) as error:
        print("Error al leer el archivo binario:", error)
        return {}


# Guardar las estadisticas en el archivo binario
def guardar_binario(datos):
    try:
        with open(ARCHIVO_BINARIO, "wb") as archivo:
            pickle.dump(datos, archivo)

    except OSError as error:
        print("Error al guardar los datos:", error)


# Agregar un personaje
def agregar_elemento():
    try:
        nombre = input("Nombre del personaje: ").strip()

        if nombre == "":
            raise ValueError("El nombre no puede estar vacio.")

        videojuego = input("Videojuego: ").strip()
        anio = int(input("Año de lanzamiento: "))
        creador = input("Creador: ").strip()

        if not videojuego or not creador:
            raise ValueError("Los campos no pueden estar vacios.")

        poder = int(input("Nivel de poder (1-100): "))
        popularidad = int(input("Popularidad (1-100): "))

        if poder < 1 or poder > 100:
            raise ValueError("El poder debe estar entre 1 y 100.")

        if popularidad < 1 or popularidad > 100:
            raise ValueError("La popularidad debe estar entre 1 y 100.")

        # Guardar informacion en el archivo de texto
        with open(ARCHIVO_TEXTO, "a", encoding="utf-8") as archivo:
            archivo.write(
                f"{nombre}|{videojuego}|{anio}|{creador}\n"
            )

        # Guardar estadisticas en el archivo binario
        datos = leer_binario()
        datos[nombre.lower()] = {
            "nombre": nombre,
            "poder": poder,
            "popularidad": popularidad
        }

        guardar_binario(datos)

        print("\nPersonaje agregado correctamente.")

    except ValueError as error:
        print("Error en los datos:", error)

    except OSError as error:
        print("Error al trabajar con el archivo:", error)


# Mostrar toda la coleccion
def mostrar_coleccion():
    archivo = None

    try:
        archivo = open(ARCHIVO_TEXTO, "r", encoding="utf-8")

        print("\n===== MI COLECCION =====")

        lineas = archivo.readlines()

        if not lineas:
            print("La coleccion esta vacia.")
            return

        for linea in lineas:
            datos = linea.strip().split("|")

            if len(datos) == 4:
                print("-------------------------")
                print("Nombre:", datos[0])
                print("Videojuego:", datos[1])
                print("Año:", datos[2])
                print("Creador:", datos[3])

    except FileNotFoundError:
        print("El archivo de texto no existe.")

    except OSError as error:
        print("Error al leer el archivo:", error)

    finally:
        if archivo is not None:
            archivo.close()
            print("\nLectura finalizada.")


# Buscar personaje por nombre
def buscar_elemento():
    nombre = input("Escribe el nombre a buscar: ").strip()

    if not nombre:
        print("Debes escribir un nombre.")
        return

    encontrado = False

    try:
        with open(ARCHIVO_TEXTO, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                datos = linea.strip().split("|")

                if len(datos) == 4 and datos[0].lower() == nombre.lower():
                    print("\nPersonaje encontrado:")
                    print("Nombre:", datos[0])
                    print("Videojuego:", datos[1])
                    print("Año:", datos[2])
                    print("Creador:", datos[3])
                    encontrado = True
                    break

        if not encontrado:
            print("No se encontro el personaje.")

    except FileNotFoundError:
        print("No existe el archivo de la coleccion.")

    except OSError as error:
        print("Error al buscar:", error)


# Mostrar datos del archivo binario
def mostrar_datos_binarios():
    nombre = input("Nombre del personaje: ").strip()

    if not nombre:
        print("Debes escribir un nombre.")
        return

    datos = leer_binario()

    personaje = datos.get(nombre.lower())

    if personaje:
        print("\n===== ESTADISTICAS DEL PERSONAJE =====")
        print("Nombre:", personaje["nombre"])
        print("Nivel de poder:", personaje["poder"])
        print("Popularidad:", personaje["popularidad"])
    else:
        print("No se encontraron estadisticas.")


# Menu principal
def menu():
    crear_archivos()

    while True:
        print("\n===== MI COLECCION DIGITAL =====")
        print("1. Agregar elemento")
        print("2. Mostrar coleccion completa")
        print("3. Buscar elemento por nombre")
        print("4. Mostrar datos binarios")
        print("5. Salir")

        try:
            opcion = int(input("Selecciona una opcion: "))

            if opcion == 1:
                agregar_elemento()

            elif opcion == 2:
                mostrar_coleccion()

            elif opcion == 3:
                buscar_elemento()

            elif opcion == 4:
                mostrar_datos_binarios()

            elif opcion == 5:
                print("Gracias por utilizar la coleccion digital.")
                break

            else:
                print("Opcion no valida.")

        except ValueError:
            print("Debes ingresar un numero valido.")


# Ejecutar el programa
menu()
