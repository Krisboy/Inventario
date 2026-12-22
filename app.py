import os

import pyodbc
from dotenv import load_dotenv
from flask import Flask, render_template

from config.database import Database
from controllers.producto_controller import ProductoController
from models.producto_model import ProductoModel

load_dotenv()

app = Flask(__name__, template_folder="views")
app.secret_key = os.getenv("SECRET_KEY", "clave_desarrollo")

controlador = ProductoController(ProductoModel(Database()))
controlador.registrar_rutas(app)


@app.errorhandler(404)
def pagina_no_encontrada():
    return render_template("error.html", mensaje="No se encontró lo que buscas."), 404


@app.errorhandler(pyodbc.Error)
def error_base_datos(error):
    app.logger.error("Error de base de datos: %s", error)
    mensaje = "No se pudo completar la operación en la base de datos."
    return render_template("error.html", mensaje=mensaje), 500


if __name__ == "__main__":
    app.run(debug=True)
