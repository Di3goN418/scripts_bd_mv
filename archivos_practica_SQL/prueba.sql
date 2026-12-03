-- =========================================================================
-- ACTIVIDAD 3. CONTROL DE INVENTARIO
-- =========================================================================

-- 8. CREAR TABLA PRODUCTOS

-- Eliminar la tabla anterior para reiniciar el ejercicio.
DROP TABLE IF EXISTS Productos;

-- Crear la tabla donde almacenaremos el inventario de productos.
CREATE TABLE Productos (

    -- Identificador único y autoincrementable.
    IdProducto INT AUTO_INCREMENT PRIMARY KEY,

    -- Nombre del producto.
    Nombre VARCHAR(100) NOT NULL,

    -- Precio unitario del producto.
    Precio DECIMAL(10,2) NOT NULL,

    -- Cantidad disponible en almacén.
    Existencia INT NOT NULL,

    -- Estado actual del inventario.
    EstadoInventario VARCHAR(30) NOT NULL

);


-- 9. PROCEDIMIENTO PARA REGISTRAR PRODUCTOS

DELIMITER //

CREATE PROCEDURE RegistrarProducto(

    -- Parámetros que recibirá el procedimiento.
    IN p_nombre VARCHAR(100),
    IN p_precio DECIMAL(10,2),
    IN p_existencia INT

)
BEGIN

    -- Variable local para almacenar el estado del inventario.
    DECLARE v_estado VARCHAR(30);

    -- Validar que el nombre no sea nulo ni esté vacío.
    IF p_nombre IS NULL OR TRIM(p_nombre) = '' THEN

        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El nombre del producto no puede estar vacio';

    -- Validar que el precio no sea negativo ni nulo.
    ELSEIF p_precio IS NULL OR p_precio < 0 THEN

        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El precio no puede ser negativo';

    -- Validar que la existencia no sea negativa ni nula.
    ELSEIF p_existencia IS NULL OR p_existencia < 0 THEN

        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La existencia no puede ser negativa';

    ELSE

        -- Primera condición: existencia igual a cero.
        IF p_existencia = 0 THEN

            SET v_estado = 'Agotado';

        -- Segunda condición: existencia de 1 a 10 unidades.
        ELSEIF p_existencia >= 1 AND p_existencia <= 10 THEN

            SET v_estado = 'Stock bajo';

        -- Tercera condición: existencia mayor a 10 unidades.
        ELSE

            SET v_estado = 'Disponible';

        END IF;

        -- Si todos los datos son correctos,
        -- insertar el producto en la tabla.
        INSERT INTO Productos (
            Nombre,
            Precio,
            Existencia,
            EstadoInventario
        )

        VALUES (
            p_nombre,
            p_precio,
            p_existencia,
            v_estado
        );

    END IF;

END //

DELIMITER ;


-- 10. PROCEDIMIENTO PARA CONSULTAR PRODUCTOS

DELIMITER //

CREATE PROCEDURE ConsultarProductos()

BEGIN

    -- Mostrar todos los registros ordenados por identificador.
    SELECT
        IdProducto,
        Nombre,
        Precio,
        Existencia,
        EstadoInventario

    FROM Productos

    ORDER BY IdProducto ASC;

END //

DELIMITER ;


-- =========================================================================
-- 11. EJECUTAR Y PROBAR LOS PROCEDIMIENTOS
-- =========================================================================


-- --- PRUEBAS ACTIVIDAD 3: CONTROL DE INVENTARIO ---
CALL RegistrarProducto('Cuaderno Profesional', 45.50, 0);
CALL RegistrarProducto('Calculadora Cientifica', 320.00, 7);
CALL RegistrarProducto('Pluma Punto Fino', 12.00, 50);

-- Consultar los registros de productos.
CALL ConsultarProductos();

-- Prueba de rechazo por precio negativo (descomentar para probar el error):
-- CALL RegistrarProducto('Mochila Escolar', -150.00, 5);