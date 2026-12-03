import oracledb
import config

con = oracledb.connect(user=config.APP_USER, password=config.APP_PASS,
                       dsn=config.DSN)
cur = con.cursor()

cal = cur.var(oracledb.NUMBER)
est = cur.var(oracledb.STRING)
cur.callproc("SP_VALIDAR_CALIFICACION", [106, cal, est])
print(f"Alumno 106 -> {cal.getvalue()} -> {est.getvalue()}")

apro = cur.var(oracledb.NUMBER)
repro = cur.var(oracledb.NUMBER)
cur.callproc("SP_ACTUALIZAR_ESTADOS", [apro, repro])
print("Aprobados:", apro.getvalue(), "| Reprobados:", repro.getvalue())

cur.execute("SELECT * FROM CALIFICACIONES ORDER BY ID_ALUMNO")
for fila in cur:
    print(fila)

con.close()