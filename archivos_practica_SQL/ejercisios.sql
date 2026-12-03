--Rev. Calificacion 100
-- 1. CREAR BASE DE DATOS
-- Crear la base de datos si todavía no existe.
CREATE DATABASE IF NOT EXISTS Escuela;

-- Seleccionar la base de datos que vamos a utilizar.
USE Escuela;


-- 1. CLASIFICACIÓN POR EDAD

-- 2. CREAR TABLA PERSONAS

-- IMPORTANTE: Esto elimina todos sus registros.
DROP TABLE IF EXISTS Personas;

-- Crear la tabla donde almacenaremos las personas clasificadas.
CREATE TABLE Personas (

    -- Identificador único y autoincrementable.
    IdPersona INT AUTO_INCREMENT PRIMARY KEY,

    -- Nombre completo de la persona.
    Nombre VARCHAR(100) NOT NULL,

    -- Edad de la persona.
    Edad INT NOT NULL,

    -- Clasificación asignada según su edad.
    Clasificacion VARCHAR(30) NOT NULL

);


-- 3. PROCESO DE CLASIFICACIÓN POR EDAD

-- Cambiar el delimitador para permitir escribir
-- varias instrucciones dentro del procedimiento.
DELIMITER //

CREATE PROCEDURE ClasificarEdad(

    -- Parámetros que recibirá el procedimiento.
    IN p_nombre VARCHAR(100),
    IN p_edad INT

)
BEGIN

    -- Variable local para almacenar la clasificación por edad.
    DECLARE v_clasificacion VARCHAR(30);

    -- Validar que el nombre no sea nulo ni esté vacío. OR TRIM(p_nombre) = '' THEN
    IF p_nombre IS NULL 

        -- Generar un error personalizado.
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El nombre no puede estar vacio';

    -- Validar que la edad no sea nula ni negativa.
    ELSEIF p_edad IS NULL OR p_edad < 0 THEN

        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'La edad no puede ser negativa';

    ELSE

        -- Primera condición: menor de 18 años.
        IF p_edad < 18 THEN

            SET v_clasificacion = 'Menor de edad';

        -- Segunda condición: entre 18 y 59 años.
        ELSEIF p_edad >= 18 AND p_edad <= 59 THEN

            SET v_clasificacion = 'Adulto';

        -- Tercera condición: 60 años o más.
        ELSE

            SET v_clasificacion = 'Adulto mayor';

        END IF;

        -- Insertar los datos de la persona con su clasificación.
        INSERT INTO Personas (
            Nombre,
            Edad,
            Clasificacion
        )

        VALUES (
            p_nombre,
            p_edad,
            v_clasificacion
        );

    END IF;

END //

DELIMITER ;


-- 4. PROCEDIMIENTO PARA CONSULTAR PERSONAS

DELIMITER //

CREATE PROCEDURE ConsultarPersonas()

BEGIN

    -- Mostrar todos los registros ordenados por identificador.
    SELECT
        IdPersona,
        Nombre,
        Edad,
        Clasificacion

    FROM Personas

    ORDER BY IdPersona ASC;

END //

DELIMITER ;


-- 2. SISTEMA DE BECAS

-- 5. CREAR TABLA BECAS_ALUMNOS

-- Eliminar la tabla anterior para reiniciar el ejercicio.
DROP TABLE IF EXISTS BecasAlumnos;

-- Crear la tabla donde almacenaremos los alumnos y su tipo de beca.
CREATE TABLE BecasAlumnos (

    -- Identificador único y autoincrementable.
    IdBeca INT AUTO_INCREMENT PRIMARY KEY,

    -- Nombre completo del alumno.
    Nombre VARCHAR(100) NOT NULL,

    -- Calificación obtenida.
    -- DECIMAL permite almacenar valores con decimales.
    Calificacion DECIMAL(5,2) NOT NULL,

    -- Tipo de beca asignada según la calificación.
    TipoBeca VARCHAR(30) NOT NULL

);


-- 6. PROCEDIMIENTO PARA ASIGNAR BECAS

DELIMITER //

CREATE PROCEDURE EvaluarBeca(

    -- Parámetros que recibirá el procedimiento.
    IN p_nombre VARCHAR(100),
    IN p_calificacion DECIMAL(5,2)

)
BEGIN

    -- Variable local para almacenar el tipo de beca.
    DECLARE v_tipo_beca VARCHAR(30);

    -- Validar que el nombre no sea nulo ni esté vacío.
    IF p_nombre IS NULL OR TRIM(p_nombre) = '' THEN

        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'El nombre no puede estar vacio';

    -- Validar que la calificación esté entre 0 y 100.
    ELSEIF p_calificacion IS NULL
        OR p_calificacion < 0
        OR p_calificacion > 100 THEN

        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Calificacion fuera de rango';

    ELSE

        -- Primera condición: calificación de 95 a 100.
        IF p_calificacion >= 95 THEN

            SET v_tipo_beca = 'Beca completa';

        -- Segunda condición: calificación de 90 a 94.99.
        ELSEIF p_calificacion >= 90 THEN

            SET v_tipo_beca = 'Media beca';

        -- Si no cumple ninguna condición anterior (menor de 90).
        ELSE

            SET v_tipo_beca = 'Sin beca';

        END IF;

        -- Registrar al alumno con el resultado de su beca.
        INSERT INTO BecasAlumnos (
            Nombre,
            Calificacion,
            TipoBeca
        )

        VALUES (
            p_nombre,
            p_calificacion,
            v_tipo_beca
        );

    END IF;

END //

DELIMITER ;


-- 7. PROCEDIMIENTO PARA CONSULTAR BECAS

DELIMITER //

CREATE PROCEDURE ConsultarBecas()

BEGIN

    -- Mostrar todos los registros ordenados por identificador.
    SELECT
        IdBeca,
        Nombre,
        Calificacion,
        TipoBeca

    FROM BecasAlumnos

    ORDER BY IdBeca ASC;

END //

DELIMITER ;



-- --- PRUEBAS ACTIVIDAD 1: CLASIFICACIÓN POR EDAD ---
CALL ClasificarEdad('Luis', 15);
CALL ClasificarEdad('Ana', 32);
CALL ClasificarEdad('Roberto', 68);

-- Consultar los registros de personas.
CALL ConsultarPersonas();


-- --- PRUEBAS ACTIVIDAD 2: SISTEMA DE BECAS ---
CALL EvaluarBeca('Valeria', 98.50);
CALL EvaluarBeca('Jorge', 92.00);
CALL EvaluarBeca('Elena', 84.50);

-- Consultar los registros de becas.
CALL ConsultarBecas();


