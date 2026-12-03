import oracledb

DSN = "192.168.56.11:1521/FREEPDB1"

# 1) Permiso para crear procedimientos (como SYSTEM)
con = oracledb.connect(user="system", password="CLAVE_SYSTEM", dsn=DSN)
cur = con.cursor()
cur.execute("GRANT CREATE PROCEDURE TO escolar")
con.close()

# 2) Tabla, datos y procedimientos (como ESCOLAR)
con = oracledb.connect(user="escolar", password="ClaveEscolar_123", dsn=DSN)
cur = con.cursor()

cur.execute("""
    CREATE TABLE CALIFICACIONES (
        ID_CALIFICACION NUMBER PRIMARY KEY,
        ID_ALUMNO       NUMBER NOT NULL,
        CALIFICACION    NUMBER(5,2),
        ESTADO          VARCHAR2(10)
    )
""")

notas = [95, 88, 72, 60, 100, 45, 70, 85, 69.5, 90, 55, 78, 82, 66, 93, 71]
datos = [(i + 1, 101 + i, n) for i, n in enumerate(notas)]
cur.executemany(
    "INSERT INTO CALIFICACIONES (ID_CALIFICACION, ID_ALUMNO, CALIFICACION) VALUES (:1, :2, :3)",
    datos
)
con.commit()

# Procedimiento 1: valida a UN alumno
cur.execute("""
CREATE OR REPLACE PROCEDURE SP_VALIDAR_CALIFICACION (
    p_id_alumno    IN  NUMBER,
    p_calificacion OUT NUMBER,
    p_estado       OUT VARCHAR2
) AS
    c_minima CONSTANT NUMBER := 70;   -- calificación mínima aprobatoria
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

# Procedimiento 2: valida a TODOS y guarda el estado en la tabla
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

# Revisar si los procedimientos compilaron bien
cur.execute("SELECT name, line, text FROM USER_ERRORS")
errores = cur.fetchall()
if errores:
    print("Errores de compilación:", errores)
else:
    print("Procedimientos creados correctamente")

# Probar procedimiento 1 con un alumno
cal = cur.var(oracledb.NUMBER)
est = cur.var(oracledb.STRING)
cur.callproc("SP_VALIDAR_CALIFICACION", [106, cal, est])
print(f"Alumno 106 -> {cal.getvalue()} -> {est.getvalue()}")

# Probar procedimiento 2
apro = cur.var(oracledb.NUMBER)
repro = cur.var(oracledb.NUMBER)
cur.callproc("SP_ACTUALIZAR_ESTADOS", [apro, repro])
print("Aprobados:", apro.getvalue(), "| Reprobados:", repro.getvalue())

cur.execute("SELECT * FROM CALIFICACIONES ORDER BY ID_ALUMNO")
for fila in cur:
    print(fila)

con.close()