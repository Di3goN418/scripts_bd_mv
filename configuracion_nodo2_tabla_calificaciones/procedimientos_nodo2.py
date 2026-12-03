import oracledb
import config

con = oracledb.connect(user=config.APP_USER, password=config.APP_PASS,
                       dsn=config.DSN)
cur = con.cursor()

cur.execute("""
CREATE OR REPLACE PROCEDURE SP_VALIDAR_CALIFICACION (
    p_id_alumno    IN  NUMBER,
    p_calificacion OUT NUMBER,
    p_estado       OUT VARCHAR2
) AS
    c_minima CONSTANT NUMBER := 70;
BEGIN
    SELECT CALIFICACION INTO p_calificacion
    FROM CALIFICACIONES
    WHERE ID_ALUMNO = p_id_alumno;

    IF p_calificacion < 0 OR p_calificacion > 100 THEN
        RAISE_APPLICATION_ERROR(-20001, 'Calificación fuera de rango (0-100)');
    ELSIF p_calificacion >= c_minima THEN
        p_estado := 'APROBADO';
    ELSE
        p_estado := 'REPROBADO';
    END IF;
EXCEPTION
    WHEN NO_DATA_FOUND THEN
        RAISE_APPLICATION_ERROR(-20002, 'El alumno no tiene calificación registrada');
END;
""")

cur.execute("""
CREATE OR REPLACE PROCEDURE SP_ACTUALIZAR_ESTADOS (
    p_aprobados  OUT NUMBER,
    p_reprobados OUT NUMBER
) AS
    c_minima CONSTANT NUMBER := 70;
BEGIN
    UPDATE CALIFICACIONES
    SET ESTADO = CASE WHEN CALIFICACION >= c_minima
                      THEN 'APROBADO' ELSE 'REPROBADO' END;

    SELECT COUNT(*) INTO p_aprobados  FROM CALIFICACIONES WHERE ESTADO = 'APROBADO';
    SELECT COUNT(*) INTO p_reprobados FROM CALIFICACIONES WHERE ESTADO = 'REPROBADO';
    COMMIT;
END;
""")

cur.execute("SELECT name, line, text FROM USER_ERRORS")
errores = cur.fetchall()
print("Errores de compilación:" if errores else "Procedimientos creados correctamente")
for e in errores:
    print(e)

con.close()