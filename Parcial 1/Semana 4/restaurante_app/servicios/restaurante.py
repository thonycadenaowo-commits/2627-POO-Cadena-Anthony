class Restaurante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.menu = []
        self.clientes = []
        self.pedidos = []

    def agregar_producto(self, producto):
        self.menu.append(producto)

    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)

    def mostrar_menu(self):
        print("\n--- MENU DEL RESTAURANTE ---")
        for numero, producto in enumerate(self.menu, start=1):
            print(f"{numero}. {producto}")

    def realizar_pedido(self, cliente, producto, cantidad):
        if cantidad <= 0:
            print("La cantidad debe ser mayor que cero.")
            return

        total = producto.precio * cantidad
        pedido = {
            "cliente": cliente.nombre,
            "producto": producto.nombre,
            "cantidad": cantidad,
            "total": total
        }
        self.pedidos.append(pedido)

        print("\n--- PEDIDO REALIZADO ---")
        print(f"Cliente: {cliente.nombre}")
        print(f"Producto: {producto.nombre}")
        print(f"Cantidad: {cantidad}")
        print(f"Total a pagar: ${total:.2f}")

    def mostrar_pedidos(self):
        print("\n--- PEDIDOS REGISTRADOS ---")
        if not self.pedidos:
            print("Todavia no hay pedidos.")
            return

        for numero, pedido in enumerate(self.pedidos, start=1):
            print(f"{numero}. {pedido['cliente']} - "
                  f"{pedido['producto']} x {pedido['cantidad']} "
                  f"- Total: ${pedido['total']:.2f}")
