-- 1. CREAR BASE DE DATOS
-- Crear la base de datos si todavía no existe.
CREATE DATABASE IF NOT EXISTS Escuela;

-- Seleccionar la base de datos que vamos a utilizar.
USE Escuela;


-- 2. CREAR TABLA ALUMNOS

-- Eliminar la tabla anterior para reiniciar el ejercicio.
-- IMPORTANTE: Esto elimina todos sus registros.
DROP TABLE IF EXISTS Alumnos;

-- Crear la tabla donde almacenaremos los alumnos.
CREATE TABLE Alumnos (

    -- Identificador único y autoincrementable.
    IdAlumno INT AUTO_INCREMENT PRIMARY KEY,

    -- Nombre completo del alumno.
    Nombre VARCHAR(100) NOT NULL,

    -- Edad del alumno.
    Edad INT NOT NULL,

    -- Calificación obtenida.
    -- DECIMAL permite almacenar valores con decimales.
    Calificacion DECIMAL(5,2) NOT NULL,

    -- Estado académico del alumno.
    Estado VARCHAR(30) NOT NULL

);


-- 3. PROCEDIMIENTO PARA INSERTAR ALUMNOS

-- Cambiar el delimitador para permitir escribir
-- varias instrucciones dentro del procedimiento.
DELIMITER //

CREATE PROCEDURE InsertarAlumno(

    -- Parámetros que recibirá el procedimiento.
    IN p_nombre VARCHAR(100),
    IN p_edad INT,
    IN p_calificacion DECIMAL(5,2)

)
BEGIN

    -- Insertar directamente el alumno.
    -- El estado inicial será INSCRITO.

    INSERT INTO Alumnos (
        Nombre,
        Edad,
        Calificacion,
        Estado
    )

    VALUES (
        p_nombre,
        p_edad,
        p_calificacion,
        'Inscrito'
    );

END //

DELIMITER ;


-- 4. PROCEDIMIENTO CON CONDICIONAL IF Y ELSE

DELIMITER //

CREATE PROCEDURE RegistrarAlumno(

    IN p_nombre VARCHAR(100),
    IN p_edad INT,
    IN p_calificacion DECIMAL(5,2)

)
BEGIN

    -- Variable local para almacenar el estado académico.
    DECLARE v_estado VARCHAR(30);

    -- Evaluar la calificación recibida.
    IF p_calificacion >= 70 THEN

        -- Si obtiene 70 o más, está aprobado.
        SET v_estado = 'Aprobado';

    ELSE

        -- Si obtiene menos de 70, está reprobado.
        SET v_estado = 'Reprobado';

    END IF;

    -- Insertar los datos del alumno.
    INSERT INTO Alumnos (
        Nombre,
        Edad,
        Calificacion,
        Estado
    )

    VALUES (
        p_nombre,
        p_edad,
        p_calificacion,
        v_estado
    );

END //

DELIMITER ;


-- 5. PROCEDIMIENTO CON IF, ELSEIF Y ELSE

DELIMITER //

CREATE PROCEDURE EvaluarAlumno(

    IN p_nombre VARCHAR(100),
    IN p_edad INT,
    IN p_calificacion DECIMAL(5,2)

)
BEGIN

    -- Variable que almacenará el resultado de la evaluación.
    DECLARE v_estado VARCHAR(30);

    -- Primera condición: calificación entre 90 y 100.
    IF p_calificacion >= 90 THEN

        SET v_estado = 'Excelente';

    -- Segunda condición: calificación entre 80 y 89.99.
    ELSEIF p_calificacion >= 80 THEN

        SET v_estado = 'Bueno';

    -- Tercera condición: calificación entre 70 y 79.99.
    ELSEIF p_calificacion >= 70 THEN

        SET v_estado = 'Suficiente';

    -- Si no cumple ninguna condición anterior.
    ELSE

        SET v_estado = 'Reprobado';

    END IF;

    -- Registrar al alumno con su clasificación.
    INSERT INTO Alumnos (
        Nombre,
        Edad,
        Calificacion,
        Estado
    )

    VALUES (
        p_nombre,
        p_edad,
        p_calificacion,
        v_estado
    );

END //

DELIMITER ;


-- 6. PROCEDIMIENTO CON VALIDACIONES Y CONDICIONALES

DELIMITER //

CREATE PROCEDURE RegistrarAlumnoValidado(

    IN p_nombre VARCHAR(100),
    IN p_edad INT,
    IN p_calificacion DECIMAL(5,2)

)
BEGIN

    -- Variable para almacenar el estado académico.
    DECLARE v_estado VARCHAR(30);

    -- Validar que el nombre no sea nulo ni esté vacío.
    IF p_nombre IS NULL OR TRIM(p_nombre) = '' THEN

        -- Generar un error personalizado.
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El nombre no puede estar vacio';

    -- Validar que la edad sea mayor que cero.
    ELSEIF p_edad IS NULL OR p_edad <= 0 THEN

        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La edad debe ser mayor que cero';

    -- Validar que la calificación esté entre 0 y 100.

    ELSEIF p_calificacion IS NULL
        OR p_calificacion < 0
        OR p_calificacion > 100 THEN

        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Calificacion fuera de rango';

    ELSE

        -- Evaluar el resultado académico.
        IF p_calificacion >= 90 THEN

            SET v_estado = 'Excelente';

        ELSEIF p_calificacion >= 80 THEN

            SET v_estado = 'Bueno';

        ELSEIF p_calificacion >= 70 THEN

            SET v_estado = 'Suficiente';

        ELSE

            SET v_estado = 'Reprobado';

        END IF;

        -- Si todos los datos son correctos,
        -- insertar el registro en la tabla.
        INSERT INTO Alumnos (
            Nombre,
            Edad,
            Calificacion,
            Estado
        )

        VALUES (
            p_nombre,
            p_edad,
            p_calificacion,
            v_estado
        );

    END IF;

END //

DELIMITER ;


-- 7. PROCEDIMIENTO PARA ACTUALIZAR CALIFICACIONES

DELIMITER //

CREATE PROCEDURE ActualizarCalificacion(

    -- Identificador del alumno que queremos modificar.
    IN p_id INT,

    -- Nueva calificación.
    IN p_calificacion DECIMAL(5,2)

)
BEGIN

    -- Variable para almacenar el nuevo estado.
    DECLARE v_estado VARCHAR(30);

    -- Validar que la calificación sea correcta.
    IF p_calificacion IS NULL
        OR p_calificacion < 0
        OR p_calificacion > 100 THEN

        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Calificacion fuera de rango';

    ELSE

        -- Clasificar la nueva calificación.
        IF p_calificacion >= 90 THEN

            SET v_estado = 'Excelente';

        ELSEIF p_calificacion >= 80 THEN

            SET v_estado = 'Bueno';

        ELSEIF p_calificacion >= 70 THEN

            SET v_estado = 'Suficiente';

        ELSE

            SET v_estado = 'Reprobado';

        END IF;

        -- Actualizar el registro correspondiente.
        UPDATE Alumnos

        SET
            Calificacion = p_calificacion,
            Estado = v_estado

        WHERE IdAlumno = p_id;

    END IF;

END //

DELIMITER ;


-- 8. PROCEDIMIENTO PARA ELIMINAR ALUMNOS

DELIMITER //

CREATE PROCEDURE EliminarAlumno(

    IN p_id INT

)
BEGIN

    -- Eliminar el alumno cuyo identificador coincida.
    DELETE FROM Alumnos

    WHERE IdAlumno = p_id;

END //

DELIMITER ;


-- 9. PROCEDIMIENTO PARA CONSULTAR TODOS LOS ALUMNOS

DELIMITER //

CREATE PROCEDURE ConsultarAlumnos()

BEGIN

    -- Mostrar todos los registros ordenados por identificador.
    SELECT
        IdAlumno,
        Nombre,
        Edad,
        Calificacion,
        Estado

    FROM Alumnos

    ORDER BY IdAlumno ASC;

END //

DELIMITER ;


-- 10. EJECUTAR LOS PROCEDIMIENTOS

-- Insertar alumnos con el primer procedimiento.
CALL InsertarAlumno('Carlos', 20, 95);
CALL InsertarAlumno('Maria', 19, 85);

-- Insertar alumnos utilizando IF y ELSE.
CALL RegistrarAlumno('Pedro', 21, 70);
CALL RegistrarAlumno('Andrea', 20, 60);

-- Insertar alumnos utilizando IF, ELSEIF y ELSE.
CALL EvaluarAlumno('Daniel', 20, 98);
CALL EvaluarAlumno('Fernanda', 21, 85);
CALL EvaluarAlumno('Miguel', 19, 75);
CALL EvaluarAlumno('Karla', 20, 60);

-- Insertar alumnos con validaciones.
CALL RegistrarAlumnoValidado('Alejandro', 22, 90);
CALL RegistrarAlumnoValidado('Sofia', 20, 65);


-- 11. CONSULTAR LOS REGISTROS

-- Ejecutar el procedimiento de consulta.
CALL ConsultarAlumnos();


-- 12. ACTUALIZAR UNA CALIFICACION

-- Cambiar la calificación del alumno con ID 1.
CALL ActualizarCalificacion(1, 65);

-- Verificar los cambios.
CALL ConsultarAlumnos();


-- 13. ELIMINAR UN ALUMNO

-- Eliminar el alumno con ID 2.
CALL EliminarAlumno(2);

-- Verificar que el registro haya sido eliminado.
CALL ConsultarAlumnos();


--Prueba Tecnica para la 4 Unidad 1. Clasificación por edad

--Crear un procedimiento almacenado que reciba nombre y edad.
--Menor de 18: Menor de edad.
--Entre 18 y 59: Adulto.
 --60 o más: Adulto mayor.

--Actividad 2. Sistema de becas

--Crear un procedimiento que determine si un alumno obtiene una beca.
-- Calificación de 95 a 100

-- : Beca completa.
--Calificación de 90 a 94.99: Media beca.
-- Menor de 90: Sin beca.

--Actividad 3. Control de inventario

--Crear una tabla de productos con nombre, precio y existencia.

--El procedimiento deberá determinar:
--Existencia igual a cero: Agotado.
--Existencia de 1 a 10: Stock bajo.
--Existencia mayor a 10: Disponible.
--Precio negativo: Rechazar registro.