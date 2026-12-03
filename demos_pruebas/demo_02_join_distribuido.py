"""
DEMO 2: consulta distribuida con database link.
Se ejecuta en el Nodo 1: ALUMNOS (local) se une con INSCRIPCIONES y
CALIFICACIONES, que viven en el Nodo 2 y se leen con @NODO2_LINK.
El link se crea solo si todavía no existe, por lo que es re-ejecutable.
"""
import oracledb
import config

con = oracledb.connect(user=config.APP_USER, password=config.APP_PASS, dsn=config.NODO1_DSN)
cur = con.cursor()

# 1) Crear el link solo si no existe
cur.execute("SELECT COUNT(*) FROM USER_DB_LINKS WHERE DB_LINK LIKE 'NODO2_LINK%'")
if cur.fetchone()[0] == 0:
    cur.execute(f"""
        CREATE DATABASE LINK NODO2_LINK
        CONNECT TO {config.APP_USER} IDENTIFIED BY "{config.APP_PASS}"
        USING '//{config.NODO2_DSN}'
    """)
    print("Database link NODO2_LINK creado.")
else:
    print("Database link NODO2_LINK ya existía (no se vuelve a crear).")

# 2) Probar el link
cur.execute("SELECT * FROM DUAL@NODO2_LINK")
print("Prueba del link (DUAL@NODO2_LINK):", cur.fetchone())

# 3) JOIN distribuido
cur.execute("""
    SELECT A.ID_ALUMNO, A.NOMBRE, I.MATERIA, C.CALIFICACION,
           CASE WHEN C.CALIFICACION >= 70 THEN 'APROBADO' ELSE 'REPROBADO' END AS RESULTADO
    FROM ALUMNOS A
    JOIN INSCRIPCIONES@NODO2_LINK  I ON A.ID_ALUMNO = I.ID_ALUMNO
    JOIN CALIFICACIONES@NODO2_LINK C ON A.ID_ALUMNO = C.ID_ALUMNO
    ORDER BY A.ID_ALUMNO
""")
print(f"\n{'ID':<5}{'NOMBRE':<20}{'MATERIA':<30}{'CALIF':>6}  RESULTADO")
print("-" * 75)
filas = cur.fetchall()
for id_, nom, mat, cal, res in filas:
    print(f"{id_:<5}{nom:<20}{mat:<30}{cal:>6.1f}  {res}")
print(f"\nFilas devueltas por el JOIN: {len(filas)}")

# 4) Resumen
cur.execute("""
    SELECT CASE WHEN C.CALIFICACION >= 70 THEN 'APROBADO' ELSE 'REPROBADO' END, COUNT(*), ROUND(AVG(C.CALIFICACION), 1)
    FROM ALUMNOS A
    JOIN CALIFICACIONES@NODO2_LINK C ON A.ID_ALUMNO = C.ID_ALUMNO
    GROUP BY CASE WHEN C.CALIFICACION >= 70 THEN 'APROBADO' ELSE 'REPROBADO' END
""")
print("\nResumen:")
for res, total, prom in cur:
    print(f"  {res:<10} alumnos: {total:<3} promedio: {prom}")

con.commit()   # cierra la transacción distribuida
con.close()
