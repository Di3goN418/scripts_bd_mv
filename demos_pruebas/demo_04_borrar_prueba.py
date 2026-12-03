"""
DEMO 4: elimina un alumno de PRUEBA (ID mayor a 116) de los dos nodos,
para dejar la base como estaba después de la demostración.
"""
import oracledb
import config

id_al = int(input("ID del alumno de prueba a borrar (mayor a 116): "))
if id_al <= 116:
    raise SystemExit("Por seguridad, los IDs 101-116 (datos originales) no se borran.")

con1 = oracledb.connect(user=config.APP_USER, password=config.APP_PASS, dsn=config.NODO1_DSN)
con2 = oracledb.connect(user=config.APP_USER, password=config.APP_PASS, dsn=config.NODO2_DSN)
c1, c2 = con1.cursor(), con2.cursor()

c2.execute("DELETE FROM CALIFICACIONES WHERE ID_ALUMNO = :1", [id_al])
n_cal = c2.rowcount
c2.execute("DELETE FROM INSCRIPCIONES WHERE ID_ALUMNO = :1", [id_al])
n_ins = c2.rowcount
c1.execute("DELETE FROM ALUMNOS WHERE ID_ALUMNO = :1", [id_al])
n_alu = c1.rowcount

con2.commit()
con1.commit()
print(f"Borrados -> ALUMNOS: {n_alu}, INSCRIPCIONES: {n_ins}, CALIFICACIONES: {n_cal}")
con1.close()
con2.close()
