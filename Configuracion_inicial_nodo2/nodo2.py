import oracledb

con = oracledb.connect(user="escolar", password="ClaveEscolar_123",
                       dsn="192.168.56.11:1521/FREEPDB1")
cur = con.cursor()

cur.execute("DROP TABLE ALUMNOS")
cur.execute("""
    CREATE TABLE INSCRIPCIONES (
        ID_INSCRIPCION NUMBER PRIMARY KEY,
        ID_ALUMNO      NUMBER NOT NULL,
        MATERIA        VARCHAR2(100)
    )
""")
datos = [(i - 100, i, "BASES DE DATOS DISTRIBUIDAS") for i in range(101, 117)]

cur.executemany("INSERT INTO INSCRIPCIONES VALUES (:1, :2, :3)", datos)
con.commit() #procedimientomalmacenado ppar validar calificaicones aprobatorias

cur.execute("SELECT COUNT(*) FROM INSCRIPCIONES")
print("Total de inscripciones:", cur.fetchone()[0])
con.close()