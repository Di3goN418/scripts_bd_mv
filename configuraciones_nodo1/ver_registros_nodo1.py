import oracledb

con = oracledb.connect(user="escolar", password="ClaveEscolar_123",
                       dsn="192.168.56.10:1521/FREEPDB1")
cur = con.cursor()

# Verificar
cur.execute("SELECT * FROM ALUMNOS ORDER BY ID_ALUMNO")
for fila in cur:
    print(fila)

cur.execute("SELECT COUNT(*) FROM ALUMNOS")
print("Total de alumnos:", cur.fetchone()[0])

con.close()