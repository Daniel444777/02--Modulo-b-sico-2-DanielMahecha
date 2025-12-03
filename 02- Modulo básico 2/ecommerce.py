# ecommerce.py

class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio
    
    # Representación para imprimir
    def __str__(self):
        return f"{self.nombre} (${self.precio:.2f})"

class Carrito:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto, cantidad=1):
        for _ in range(cantidad):
            self.productos.append(producto)
        print(f"{cantidad}x {producto.nombre} agregado al carrito.")

    def calcular_total(self):
        total = sum(p.precio for p in self.productos)
        return total

# Simulación de Uso
if __name__ == '__main__':
    # 1. Definir productos
    laptop = Producto("Laptop Gamer", 1200.00)
    mouse = Producto("Mouse Óptico", 25.50)

    # 2. Crear un carrito
    mi_carrito = Carrito()

    # 3. Agregar productos
    mi_carrito.agregar_producto(laptop)
    mi_carrito.agregar_producto(mouse, 2)

    # 4. Calcular el total
    total_a_pagar = mi_carrito.calcular_total()
    
    print("\n--- RESULTADO DEL E-COMMERCE ---")
    print("Productos en el carrito:")
    for p in mi_carrito.productos:
        print(f"- {p}")
        
    print(f"\nTotal a pagar: ${total_a_pagar:.2f}") 
    # Debería ser $1251.00 (1200 + 25.50 * 2)