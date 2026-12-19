from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    print("====================================")
    print("   GRAN CHIFA CHINO JUAN")
    print("====================================")

    restaurante = Restaurante("Gran Chifa Chino Juan")

    # Crear productos para el menu
    producto1 = Producto("Chaulafan", 6.50, "Arroz")
    producto2 = Producto("Chaulafan mixto", 8.50, "Arroz")
    producto3 = Producto("Tallarin especial", 7.50, "Tallarin")
    producto4 = Producto("Sopa Wantan", 4.00, "Sopa")

    # Agregar productos al restaurante
    restaurante.agregar_producto(producto1)
    restaurante.agregar_producto(producto2)
    restaurante.agregar_producto(producto3)
    restaurante.agregar_producto(producto4)

    # Crear y registrar un cliente de ejemplo
    cliente1 = Cliente("Anthony Leonel Cadena Torres", "No registrado")
    restaurante.registrar_cliente(cliente1)

    restaurante.mostrar_menu()

    print("\n--- DATOS DEL CLIENTE ---")
    cliente1.mostrar_informacion()

    # Registrar un pedido de ejemplo
    restaurante.realizar_pedido(cliente1, producto2, 1)
    restaurante.mostrar_pedidos()


if __name__ == "__main__":
    main()
