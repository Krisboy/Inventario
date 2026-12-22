## <KRISTIAN BOYS MARTINEZ ALTAMIRANO>

## Requisitos

- Python 3.10 o superior
- SQL Server
- ODBC Driver 18 for SQL Server

## Instalación

1. Clonar el repositorio.

2. Crear y activar el entorno virtual (Windows):

   python -m venv venv
   venv\Scripts\activate

3. Instalar las dependencias :

   pip install -r requirements.txt

4. Ejecutar archivo sql InventarioExamen.sql, el script lleva drop por si hay una tabla existente tener cuidado

5. crear archivo .env copiando lo que hay en .env.example

## Ejecución
   python app.py


## Consultar la base de datos (asi lo hice yo)

extensión SQL Server mssql de VSCode, levantando una conexion con los datos que vienen en el .env