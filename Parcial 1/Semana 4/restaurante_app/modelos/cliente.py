class Cliente:
    def __init__(self, nombre, telefono):
        self.nombre = nombre
        self.telefono = telefono

    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre}")
        print(f"Telefono: {self.telefono}")

    def __str__(self):
        return self.nombre
