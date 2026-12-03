"""
DEMO 1: agregar un alumno nuevo en los dos nodos.
  - Nodo 1: tabla ALUMNOS
  - Nodo 2: tablas INSCRIPCIONES y CALIFICACIONES
Se puede ejecutar todas las veces que se quiera (cada vez pide un ID nuevo).
"""
import oracledb
import config


def pedir(texto, defecto=None):
    suf = f" [{defecto}]" if defecto is not None else ""
    valor = input(f"{texto}{suf}: ").strip()
    return valor if valor else defecto


con1 = oracledb.connect(user=config.APP_USER, password=config.APP_PASS, dsn=config.NODO1_DSN)
con2 = oracledb.connect(user=config.APP_USER, password=config.APP_PASS, dsn=config.NODO2_DSN)
cur1, cur2 = con1.cursor(), con2.cursor()

cur1.execute("SELECT NVL(MAX(ID_ALUMNO), 100) + 1 FROM ALUMNOS")
sugerido = int(cur1.fetchone()[0])

print("=== Alta de alumno nuevo (Nodo 1 + Nodo 2) ===")
id_alumno = int(pedir("ID del alumno", sugerido))
nombre = pedir("Nombre")
carrera = pedir("Carrera", "Ingeniería en Sistemas")
materia = pedir("Materia", "BASES DE DATOS DISTRIBUIDAS")
calif = float(pedir("Calificación (0-100)", 80))

if not 0 <= calif <= 100:
    raise SystemExit("La calificación debe estar entre 0 y 100")

try:
    # Nodo 2: inscripción y calificación
    cur2.execute("SELECT NVL(MAX(ID_INSCRIPCION), 0) + 1 FROM INSCRIPCIONES")
    id_insc = cur2.fetchone()[0]
    cur2.execute("SELECT NVL(MAX(ID_CALIFICACION), 0) + 1 FROM CALIFICACIONES")
    id_cal = cur2.fetchone()[0]

    cur2.execute("INSERT INTO INSCRIPCIONES (ID_INSCRIPCION, ID_ALUMNO, MATERIA) VALUES (:1, :2, :3)",
                 [id_insc, id_alumno, materia])
    cur2.execute("INSERT INTO CALIFICACIONES (ID_CALIFICACION, ID_ALUMNO, CALIFICACION) VALUES (:1, :2, :3)",
                 [id_cal, id_alumno, calif])

    # Nodo 1: alumno
    cur1.execute("INSERT INTO ALUMNOS (ID_ALUMNO, NOMBRE, CARRERA) VALUES (:1, :2, :3)",
                 [id_alumno, nombre, carrera])

    # Son dos transacciones locales independientes (una por nodo)
    con2.commit()
    con1.commit()
    print(f"\nAlumno {id_alumno} agregado en ambos nodos.")
except oracledb.DatabaseError as e:
    con1.rollback()
    con2.rollback()
    print("\nNo se pudo agregar (se canceló todo):", e)

cur1.execute("SELECT COUNT(*) FROM ALUMNOS")
print("Nodo 1 - ALUMNOS:", cur1.fetchone()[0])
cur2.execute("SELECT COUNT(*) FROM INSCRIPCIONES")
print("Nodo 2 - INSCRIPCIONES:", cur2.fetchone()[0])
cur2.execute("SELECT COUNT(*) FROM CALIFICACIONES")
print("Nodo 2 - CALIFICACIONES:", cur2.fetchone()[0])

con1.close()
con2.close()
