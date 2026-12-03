import oracledb
import config

con = oracledb.connect(user=config.APP_USER, password=config.APP_PASS,
                       dsn=config.DSN)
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
con.close()
print("Tabla CALIFICACIONES creada con", len(datos), "registros")