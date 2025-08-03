import abc

# --- Interfaces (simuladas con ABC en Python) ---
# La interfaz 'Gestionable' debe heredar de abc.ABC para poder usar @abc.abstractmethod
class Gestionable(abc.ABC):
    """
    Define un conjunto de operaciones de gestión de stock que cualquier producto
    en el inventario debe ser capaz de realizar.
    """
    @abc.abstractmethod
    def agregar_stock(self, cantidad: int):
        """Agrega una cantidad específica al stock del producto."""
        pass

    @abc.abstractmethod
    def vender_stock(self, cantidad: int):
        """Vende una cantidad específica del stock del producto."""
        pass

    @abc.abstractmethod
    def obtener_stock_actual(self) -> int:
        """Retorna la cantidad actual en stock del producto."""
        pass

    @abc.abstractmethod
    def calcular_valor_total(self) -> float:
        """Calcula el valor monetario total del stock de este producto."""
        pass

# --- Clases Abstractas ---

# La clase Producto ahora solo hereda de Gestionable.
# Como Gestionable ya hereda de abc.ABC, Producto también es una ABC.
class Producto(Gestionable):
    """
    Clase base abstracta para todos los productos.
    Define las propiedades comunes y los métodos base que todos los productos
    deben tener o implementar. Hereda de Gestionable para asegurar la gestión de stock.
    """
    def __init__(self, id_producto: str, nombre: str, precio_unitario: float, stock: int):
        if not id_producto or not nombre or precio_unitario <= 0 or stock < 0:
            raise ValueError("Datos de producto inválidos: ID, nombre, precio o stock no válidos.")
        self._id_producto = id_producto  # Atributo protegido
        self._nombre = nombre
        self._precio_unitario = precio_unitario
        self._stock = stock

    # Propiedades (getters) para acceder a los atributos protegidos
    @property
    def id_producto(self) -> str:
        return self._id_producto

    @property
    def nombre(self) -> str:
        return self._nombre

    @property
    def precio_unitario(self) -> float:
        return self._precio_unitario

    # Implementación de los métodos de la interfaz Gestionable
    def agregar_stock(self, cantidad: int):
        if cantidad <= 0:
            raise ValueError("La cantidad a agregar debe ser positiva.")
        self._stock += cantidad
        print(f"Se agregaron {cantidad} unidades de {self._nombre}. Stock actual: {self._stock}")

    def vender_stock(self, cantidad: int):
        if cantidad <= 0:
            raise ValueError("La cantidad a vender debe ser positiva.")
        if cantidad > self._stock:
            raise ValueError(f"Stock insuficiente para vender {cantidad} unidades de {self._nombre}. Stock actual: {self._stock}")
        self._stock -= cantidad
        print(f"Se vendieron {cantidad} unidades de {self._nombre}. Stock actual: {self._stock}")

    def obtener_stock_actual(self) -> int:
        return self._stock

    def calcular_valor_total(self) -> float:
        return self._precio_unitario * self._stock

    @abc.abstractmethod
    def mostrar_info(self):
        """
        Método abstracto que cada subclase concreta de Producto debe implementar
        para mostrar su información específica.
        """
        pass

# --- Clases Concretas (Ejemplos de Polimorfismo) ---

class Electronico(Producto):
    """Representa un producto electrónico."""
    def __init__(self, id_producto: str, nombre: str, precio_unitario: float, stock: int, marca: str, garantia_meses: int):
        super().__init__(id_producto, nombre, precio_unitario, stock)
        self._marca = marca
        self._garantia_meses = garantia_meses

    def mostrar_info(self):
        print(f"--- Producto Electrónico ---")
        print(f"ID: {self.id_producto}")
        print(f"Nombre: {self.nombre}")
        print(f"Precio Unitario: ${self.precio_unitario:.2f}")
        print(f"Stock Actual: {self.obtener_stock_actual()} unidades")
        print(f"Marca: {self._marca}")
        print(f"Garantía: {self._garantia_meses} meses")
        print(f"Valor Total en Inventario: ${self.calcular_valor_total():.2f}")

class Alimento(Producto):
    """Representa un producto alimenticio."""
    def __init__(self, id_producto: str, nombre: str, precio_unitario: float, stock: int, fecha_vencimiento: str, tipo_alimento: str):
        super().__init__(id_producto, nombre, precio_unitario, stock)
        self._fecha_vencimiento = fecha_vencimiento
        self._tipo_alimento = tipo_alimento

    def mostrar_info(self):
        print(f"--- Producto Alimenticio ---")
        print(f"ID: {self.id_producto}")
        print(f"Nombre: {self.nombre}")
        print(f"Precio Unitario: ${self.precio_unitario:.2f}")
        print(f"Stock Actual: {self.obtener_stock_actual()} unidades")
        print(f"Fecha de Vencimiento: {self._fecha_vencimiento}")
        print(f"Tipo de Alimento: {self._tipo_alimento}")
        print(f"Valor Total en Inventario: ${self.calcular_valor_total():.2f}")

class Ropa(Producto):
    """Representa una prenda de vestir."""
    def __init__(self, id_producto: str, nombre: str, precio_unitario: float, stock: int, talla: str, material: str):
        super().__init__(id_producto, nombre, precio_unitario, stock)
        self._talla = talla
        self._material = material

    def mostrar_info(self):
        print(f"--- Producto de Ropa ---")
        print(f"ID: {self.id_producto}")
        print(f"Nombre: {self.nombre}")
        print(f"Precio Unitario: ${self.precio_unitario:.2f}")
        print(f"Stock Actual: {self.obtener_stock_actual()} unidades")
        print(f"Talla: {self._talla}")
        print(f"Material: {self._material}")
        print(f"Valor Total en Inventario: ${self.calcular_valor_total():.2f}")

# --- Sistema de Gestión del Inventario ---

class SistemaInventario:
    """
    Clase principal que gestiona la colección de todos los productos.
    Interactúa con los productos a través de sus interfaces comunes,
    demostrando el polimorfismo.
    """
    def __init__(self):
        self._productos = {}  # Diccionario: {id_producto: objeto_producto}

    def agregar_producto(self, producto: Producto):
        """
        Agrega un producto al inventario. Acepta cualquier objeto que sea
        una subclase de 'Producto', gracias al polimorfismo.
        """
        if not isinstance(producto, Producto):
            raise TypeError("Solo se pueden agregar objetos de tipo Producto o sus subclases.")
        if producto.id_producto in self._productos:
            print(f"Advertencia: El producto con ID {producto.id_producto} ya existe. Se actualizará.")
        self._productos[producto.id_producto] = producto
        print(f"Producto '{producto.nombre}' (ID: {producto.id_producto}) agregado/actualizado en el inventario.")

    def obtener_producto(self, id_producto: str) -> Producto:
        """Busca y retorna un producto por su ID."""
        return self._productos.get(id_producto)

    def listar_todos_los_productos(self):
        """
        Lista la información detallada de todos los productos en el inventario.
        El polimorfismo permite que cada producto "sepa" cómo mostrar su propia info.
        """
        if not self._productos:
            print("El inventario está vacío.")
            return

        print("\n--- Listado Completo del Inventario ---")
        for producto_id, producto in self._productos.items():
            producto.mostrar_info()  # Polimorfismo en acción
            print("-" * 30)

    def valor_total_inventario(self):
        """Calcula el valor monetario total de todos los productos en el inventario."""
        valor_total = sum(producto.calcular_valor_total() for producto in self._productos.values())
        print(f"\n--- Valor Total del Inventario: ${valor_total:.2f} ---")

    def gestionar_stock_producto(self, id_producto: str, operacion: str, cantidad: int):
        """
        Permite agregar o vender stock de un producto específico.
        Utiliza los métodos de la interfaz 'Gestionable'.
        """
        producto = self.obtener_producto(id_producto)
        if not producto:
            print(f"Error: Producto con ID '{id_producto}' no encontrado en el inventario.")
            return

        try:
            if operacion == "agregar":
                producto.agregar_stock(cantidad)
            elif operacion == "vender":
                producto.vender_stock(cantidad)
            else:
                print("Operación no válida. Use 'agregar' o 'vender'.")
        except ValueError as e:
            print(f"Error al gestionar stock: {e}")

# --- Ejemplo de Uso del Sistema ---
if __name__ == "__main__":
    sistema = SistemaInventario()

    # 1. Crear diferentes tipos de productos
    laptop = Electronico("E001", "Laptop Dell XPS 15", 1450.00, 10, "Dell", 24)
    manzanas = Alimento("A002", "Manzanas Gala (kg)", 3.20, 75, "2025-08-25", "Fruta")
    camiseta = Ropa("R003", "Camiseta Básica Algodón", 18.50, 40, "M", "Algodón")
    smartwatch = Electronico("E004", "Smartwatch Galaxy Watch 7", 420.00, 15, "Samsung", 12)

    # 2. Agregar productos al inventario
    print("--- Agregando productos al inventario ---")
    sistema.agregar_producto(laptop)
    sistema.agregar_producto(manzanas)
    sistema.agregar_producto(camiseta)
    sistema.agregar_producto(smartwatch)

    print("\n" + "="*70 + "\n")

    # 3. Listar todos los productos
    print("--- Listado inicial de productos ---")
    sistema.listar_todos_los_productos()

    print("\n" + "="*70 + "\n")

    # 4. Gestionar stock de productos
    print("--- Realizando operaciones de stock ---")
    sistema.gestionar_stock_producto("E001", "vender", 2)
    sistema.gestionar_stock_producto("A002", "agregar", 25)
    sistema.gestionar_stock_producto("R003", "vender", 5)
    sistema.gestionar_stock_producto("E001", "vender", 15)
    sistema.gestionar_stock_producto("P999", "agregar", 10)

    print("\n" + "="*70 + "\n")

    # 5. Volver a listar para ver los cambios
    print("--- Listado de productos después de operaciones de stock ---")
    sistema.listar_todos_los_productos()

    print("\n" + "="*70 + "\n")

    # 6. Calcular el valor total del inventario
    sistema.valor_total_inventario()

    print("\n" + "="*70 + "\n")

    # 7. Demostración de cómo se puede usar la interfaz Gestionable directamente
    print("\n--- Demostración de la interfaz 'Gestionable' ---")
    productos_gestionables = [laptop, manzanas, camiseta]

    for item in productos_gestionables:
        print(f"Procesando: {item.nombre}, Stock antes: {item.obtener_stock_actual()}")
        try:
            item.vender_stock(1)
            print(f"Stock después de vender 1: {item.obtener_stock_actual()}")
        except ValueError as e:
            print(f"Error al vender: {e}")
        print("-" * 20)
    