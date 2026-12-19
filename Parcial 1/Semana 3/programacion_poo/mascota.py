# Clase que representa una mascota mediante programación orientada a objetos.

class Mascota:
    """Modelo de una mascota con sus atributos y comportamientos."""

    def __init__(self, nombre, especie, edad):
        # Atributos que describen a cada mascota.
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra los datos del objeto mascota."""
        print("\n--- Información de la mascota ---")
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad} años")

    def hacer_sonido(self):
        """Muestra un sonido según la especie registrada."""
        especie = self.especie.lower()

        if especie == "perro":
            print(f"{self.nombre} dice: ¡Guau, guau!")
        elif especie == "gato":
            print(f"{self.nombre} dice: ¡Miau!")
        else:
            print(f"{self.nombre} hace un sonido característico de su especie.")
