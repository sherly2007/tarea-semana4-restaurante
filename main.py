from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Crear restaurante
restaurante = Restaurante()

# Crear productos
producto1 = Producto("Hamburguesa", 5.50)
producto2 = Producto("Gaseosa", 1.50)

# Crear clientes
cliente1 = Cliente("Sherly Grefa", "0979655736")
cliente2 = Cliente("Fabian Andy", "0980687833")

# Agregar productos
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)

# Agregar clientes
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

# Mostrar información
restaurante.mostrar_informacion()
