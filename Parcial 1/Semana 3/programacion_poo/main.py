# Programa principal para gestionar mascotas utilizando la clase Mascota.
from mascota import Mascota


# Se solicitan los datos para crear el primer objeto.
print("--- Registro de la primera mascota ---")
nombre1 = input("Nombre: ")
especie1 = input("Especie: ")
edad1 = int(input("Edad: "))

# Se solicitan los datos para crear el segundo objeto.
print("\n--- Registro de la segunda mascota ---")
nombre2 = input("Nombre: ")
especie2 = input("Especie: ")
edad2 = int(input("Edad: "))

# Creación de dos objetos independientes de la clase Mascota.
mascota1 = Mascota(nombre1, especie1, edad1)
mascota2 = Mascota(nombre2, especie2, edad2)

# Se ejecutan los métodos de cada objeto.
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

mascota2.mostrar_informacion()
mascota2.hacer_sonido()
