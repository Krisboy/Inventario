from flask import abort, flash, redirect, render_template, request, url_for

from models.producto import Producto


class ProductoController:
    def __init__(self, modelo):
        self._modelo = modelo

    def registrar_rutas(self, app):
        app.add_url_rule("/", "productos", self.listar)
        app.add_url_rule(
            "/productos/nuevo", "crear_producto", self.crear, methods=["GET", "POST"]
        )
        app.add_url_rule(
            "/productos/<int:id>/editar",
            "editar_producto",
            self.editar,
            methods=["GET", "POST"],
        )
        app.add_url_rule(
            "/productos/<int:id>/eliminar",
            "eliminar_producto",
            self.eliminar,
            methods=["GET", "POST"],
        )

    def listar(self):
        productos = self._modelo.obtener_todos()
        return render_template("productos/listado.html", productos=productos)

    def crear(self):
        errores = {}
        if request.method == "POST":
            producto = Producto()
            errores = producto.asignar_datos(request.form)
            if not errores:
                self._modelo.crear(producto)
                flash("Producto registrado.")
                return redirect(url_for("productos"))

        return render_template(
            "productos/formulario.html",
            titulo="Nuevo producto",
            datos=request.form,
            errores=errores,
        )



    def editar(self, id):
        producto = self._buscar_producto(id)
        datos = producto
        errores = {}
        if request.method == "POST":
            datos = request.form
            errores = producto.asignar_datos(datos)
            if not errores:
                self._modelo.actualizar(producto)
                flash("Producto actualizado.")
                
                return redirect(url_for("productos"))

        return render_template(
            "productos/formulario.html",
            titulo="Editar producto",
            datos=datos,
            errores=errores,
        )

    def eliminar(self, id):
        producto = self._buscar_producto(id)
        if request.method == "POST":
            self._modelo.eliminar(id)
            flash("Producto eliminado.")

            return redirect(url_for("productos"))

        return render_template("productos/eliminar.html", producto=producto)

    def _buscar_producto(self, id):
        producto = self._modelo.obtener_por_id(id)
        if producto is None:
            abort(404)

        return producto
