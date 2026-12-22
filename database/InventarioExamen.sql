IF DB_ID('InventarioExamen') IS NULL
    CREATE DATABASE InventarioExamen;
GO

USE InventarioExamen;
GO

IF OBJECT_ID('dbo.Productos', 'U') IS NOT NULL
    DROP TABLE dbo.Productos;
GO

CREATE TABLE dbo.Productos (
    Id INT IDENTITY(1,1) PRIMARY KEY,
    Nombre NVARCHAR(250) NOT NULL,
    Descripcion NVARCHAR(300) NULL,
    Precio DECIMAL(10,2) NOT NULL,
    Stock INT NOT NULL DEFAULT 0,
    FechaRegistro DATETIME DEFAULT GETDATE(),
    CONSTRAINT CK_Productos_Precio CHECK (Precio >= 0),
    CONSTRAINT CK_Productos_Stock CHECK (Stock >= 0)
    /* CONSTRAINT DF_Productos_Stock DEFAULT 0 FOR Stock */
);
GO

INSERT INTO dbo.Productos (Nombre, Descripcion, Precio, Stock) 
VALUES
    (N'Teclado', N'Teclado mecanico con RGB', 100.00, 15),
    (N'Mouse', N'Mouse con receptor', 200.50, 40),
    (N'Monitor 27 pulgadas', N'Monitor Full HD 4K', 2500.00, 8),
    (N'Audífonos', NULL, 600.00, 22),
    (N'Memoria USB 64 GB', NULL, 400.00, 60);
GO
