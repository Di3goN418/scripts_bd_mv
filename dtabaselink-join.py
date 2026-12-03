import oracledb

con = oracledb.connect(user="escolar", password="ClaveEscolar_123",
                       dsn="192.168.56.10:1521/FREEPDB1")
cur = con.cursor()
cur.execute("""
    CREATE DATABASE LINK NODO2_LINK
    CONNECT TO escolar IDENTIFIED BY "ClaveEscolar_123"
    USING '//192.168.56.11:1521/FREEPDB1'
""")

cur.execute("SELECT * FROM DUAL@NODO2_LINK")
print(cur.fetchone())

cur.execute("""
    SELECT A.NOMBRE, I.MATERIA
    FROM ALUMNOS A
    JOIN INSCRIPCIONES@NODO2_LINK I ON A.ID_ALUMNO = I.ID_ALUMNO
    ORDER BY A.ID_ALUMNO
""")
for fila in cur:
    print(fila)
con.close()