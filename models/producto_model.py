from models.producto import Producto


class ProductoModel:
    def __init__(self, database):
        self._database = database

    def obtener_todos(self):
        sql = """
                SELECT Id, 
                Nombre, 
                Descripcion, 
                Precio, 
                Stock, 
                FechaRegistro
            FROM 
                Productos
            ORDER BY Id
        """
        with self._database.cursor() as cursor:
            cursor.execute(sql)
            return [self._crear_producto(fila) for fila in cursor.fetchall()]

    def obtener_por_id(self, id):
        sql = """
            SELECT 
                Id, 
                Nombre, 
                Descripcion, 
                Precio, 
                Stock, 
                FechaRegistro
            FROM 
                Productos
            WHERE 
                Id = ?
        """
        with self._database.cursor() as cursor:
            cursor.execute(sql, (id,))
            fila = cursor.fetchone()
        return self._crear_producto(fila) if fila else None

    def crear(self, producto):
        sql = """
            INSERT INTO  Productos 
                (Nombre, Descripcion, Precio, Stock)
            VALUES 
                (?, ?, ?, ?)
        """
        with self._database.cursor() as cursor:
            cursor.execute(sql, (
                producto.nombre,
                producto.descripcion,
                producto.precio,
                producto.stock,
            ))

    def actualizar(self, producto):
        sql = """
            UPDATE 
                Productos
            SET 
                Nombre = ?, 
                Descripcion = ?, 
                Precio = ?, 
                Stock = ?
            WHERE 
                Id = ?
        """
        with self._database.cursor() as cursor:
            cursor.execute(sql, (
                producto.nombre,
                producto.descripcion,
                producto.precio,
                producto.stock,
                producto.id,
            ))

    def eliminar(self, id):
        with self._database.cursor() as cursor:
            cursor.execute("DELETE FROM Productos WHERE Id = ?", (id,))

    def _crear_producto(self, fila):
        producto = Producto(id=fila[0], fecha_registro=fila[5])
        producto.nombre = fila[1]
        producto.descripcion = fila[2]
        producto.precio = fila[3]
        producto.stock = fila[4]
        return producto
