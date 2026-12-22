import os
from contextlib import contextmanager

import pyodbc


class Database:
    def __init__(self):
        
        self.__driver = os.getenv("DB_DRIVER", "ODBC Driver 18 for SQL Server")
        self.__servidor = os.getenv("DB_SERVER", "localhost")
        self.__nombre = os.getenv("DB_NAME", "InventarioExamen")
        self.__usuario = os.getenv("DB_USER", "")
        self.__password = os.getenv("DB_PASSWORD", "")

    def __cadena_conexion(self):
        cadena = (
            f"DRIVER={{{self.__driver}}};"
            f"SERVER={self.__servidor};"
            f"DATABASE={self.__nombre};"
            "TrustServerCertificate=yes;"
        )

        if self.__usuario:
            return cadena + f"UID={self.__usuario};PWD={self.__password};"
        return cadena + "Trusted_Connection=yes;"


    @contextmanager
    def cursor(self):
        conexion = pyodbc.connect(self.__cadena_conexion(), timeout=5)
        try:
            yield conexion.cursor()
            conexion.commit()
        except Exception:
            conexion.rollback()
            raise
        finally:
            conexion.close()
