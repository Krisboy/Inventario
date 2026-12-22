from decimal import Decimal, InvalidOperation


class Producto:
    CAMPOS = ("nombre", "descripcion", "precio", "stock")
    PRECIO_MAXIMO = Decimal("100000000")
    STOCK_MAXIMO = 10000

    def __init__(self, id=None, fecha_registro=None):
        self._id = id
        self._nombre = ""
        self._descripcion = None
        self._precio = None
        self._stock = None
        self._fecha_registro = fecha_registro

    @property
    def id(self):
        return self._id

    @property
    def fecha_registro(self):
        return self._fecha_registro

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, valor):
        valor = (valor or "").strip()
        if not valor:
            raise ValueError("El nombre es obligatorio.")
        if len(valor) > 250:
            raise ValueError("El nombre no puede pasar de 250 caracteres.")
        self._nombre = valor

    @property
    def descripcion(self):
        return self._descripcion

    @descripcion.setter
    def descripcion(self, valor):
        valor = (valor or "").strip()
        if len(valor) > 300:
            raise ValueError("La descripción no puede pasar de 300 caracteres.")
        self._descripcion = valor or None

    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self, valor):
        if valor is None or str(valor).strip() == "":
            raise ValueError("El precio es obligatorio.")
        try:
            precio = Decimal(str(valor).strip())
        except InvalidOperation:
            raise ValueError("El precio debe ser un numero.")
        if not precio.is_finite():
            raise ValueError("El precio debe ser un numero.")
        if precio < 0:
            raise ValueError("El precio no puede ser negativo.")
        if precio > self.PRECIO_MAXIMO:
            raise ValueError("El precio es demasiado alto.")
        if precio != round(precio, 2):
            raise ValueError("El precio solo puede tener 2 decimles.")
        self._precio = round(precio, 2)

    @property
    def stock(self):
        return self._stock

    @stock.setter
    def stock(self, valor):
        if valor is None or str(valor).strip() == "":
            raise ValueError("El stock es obligatorio.")
        try:
            stock = int(str(valor).strip())
        except ValueError:
            raise ValueError("El stock debe ser un numero entero.")
        if stock < 0:
            raise ValueError("El stock no puede ser negativo.")
        if stock > self.STOCK_MAXIMO:
            raise ValueError("El stock es demasiado alto.")
        self._stock = stock

    def asignar_datos(self, datos):
        """Asigna los campos y regresa los errores encontrados por campo."""
        errores = {}
        for campo in self.CAMPOS:
            try:
                setattr(self, campo, datos.get(campo))
            except ValueError as error:
                errores[campo] = str(error)
        return errores
