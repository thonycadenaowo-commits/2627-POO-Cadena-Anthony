# Programa de gestión de mascotas usando programación tradicional.
# Se utilizan variables y funciones, sin clases ni objetos.

def registrar_mascota():
    """Solicita por teclado los datos de una mascota y los devuelve."""
    print("\n--- Registro de mascota ---")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = int(input("Ingrese la edad de la mascota: "))

    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    """Muestra de forma organizada los datos registrados."""
    print("\n--- Información de la mascota ---")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad: {edad} años")


# Registro y visualización de una mascota.
nombre, especie, edad = registrar_mascota()
mostrar_informacion(nombre, especie, edad)
