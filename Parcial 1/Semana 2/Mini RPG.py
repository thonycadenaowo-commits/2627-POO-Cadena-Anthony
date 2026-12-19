print("Bienvenido al juego")

nombre ="Cadenheard"
vida = 100
ataque = 20

print(f"Nombre del heroe: {nombre}")
print(f"HP: {vida}")
print(f"ATK: {ataque}")

class Personajes:
    def __init__(self, nombre, vida, ataque):
        self.nombre = nombre
        self.vida = vida
        self.ataque = ataque
    def atacar(self, objetivo):
        print(f"{self.nombre} ataca a {objetivo.nombre}")
        objetivo.recibir_dano(self.ataque)
    def recibir_dano(self, cantidad):
        self.vida -= cantidad
        print(f"{self.nombre} ha recibido {cantidad} de daño")
    
heroe1 = Personajes("Cadenheard", 100, 20)
heroe2 = Personajes("ChaulafanX", 150, 35)
heroe1.atacar(heroe2)


print(heroe1.nombre)
print(heroe1.vida)
print(heroe1.ataque)

print(heroe2.nombre)
print(heroe2.vida)
print(heroe2.ataque)