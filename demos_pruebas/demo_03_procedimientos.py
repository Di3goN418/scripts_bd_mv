"""
DEMO 3: uso de los procedimientos almacenados (viven en el Nodo 2).
Los procedimientos YA están creados por procedimientos_nodo2.py; este script
solo los ejecuta, así que se puede repetir las veces que se quiera.
Si se modificara la lógica, se vuelve a correr procedimientos_nodo2.py
(usa CREATE OR REPLACE).
"""
import oracledb
import config

con2 = oracledb.connect(user=config.APP_USER, password=config.APP_PASS, dsn=config.NODO2_DSN)
cur2 = con2.cursor()

cur2.execute("""SELECT OBJECT_NAME, STATUS FROM USER_OBJECTS
                WHERE OBJECT_TYPE = 'PROCEDURE' ORDER BY 1""")
procs = cur2.fetchall()
if not procs:
    raise SystemExit("No hay procedimientos. Ejecuta primero procedimientos_nodo2.py")
print("Procedimientos en el Nodo 2:", procs)


def validar_local():
    id_al = int(input("ID del alumno: "))
    cal, est = cur2.var(oracledb.NUMBER), cur2.var(oracledb.STRING)
    try:
        cur2.callproc("SP_VALIDAR_CALIFICACION", [id_al, cal, est])
        print(f"  Alumno {id_al}: {cal.getvalue()} -> {est.getvalue()}")
    except oracledb.DatabaseError as e:
        print("  Error del procedimiento:", e)


def actualizar_todos():
    apro, repro = cur2.var(oracledb.NUMBER), cur2.var(oracledb.NUMBER)
    cur2.callproc("SP_ACTUALIZAR_ESTADOS", [apro, repro])
    print(f"  Aprobados: {apro.getvalue():.0f} | Reprobados: {repro.getvalue():.0f}")


def validar_remoto():
    """Llama al procedimiento del Nodo 2 desde el Nodo 1 usando el database link."""
    id_al = int(input("ID del alumno: "))
    con1 = oracledb.connect(user=config.APP_USER, password=config.APP_PASS, dsn=config.NODO1_DSN)
    cur1 = con1.cursor()
    cal, est = cur1.var(oracledb.NUMBER), cur1.var(oracledb.STRING)
    try:
        cur1.execute("BEGIN SP_VALIDAR_CALIFICACION@NODO2_LINK(:1, :2, :3); END;",
                     [id_al, cal, est])
        print(f"  (desde Nodo 1 via link) Alumno {id_al}: {cal.getvalue()} -> {est.getvalue()}")
    except oracledb.DatabaseError as e:
        print("  Error:", e)
    con1.rollback()
    con1.close()


def ver_tabla():
    cur2.execute("SELECT ID_CALIFICACION, ID_ALUMNO, CALIFICACION, ESTADO FROM CALIFICACIONES ORDER BY ID_ALUMNO")
    print(f"  {'ID':<5}{'ALUMNO':<8}{'CALIF':>7}  ESTADO")
    for i, a, c, e in cur2:
        print(f"  {i:<5}{a:<8}{c:>7.1f}  {e or '(sin validar)'}")


acciones = {
    "1": ("Validar un alumno (procedimiento local)", validar_local),
    "2": ("Actualizar el estado de TODOS los alumnos", actualizar_todos),
    "3": ("Validar un alumno desde el Nodo 1 (database link)", validar_remoto),
    "4": ("Ver tabla CALIFICACIONES", ver_tabla),
}
while True:
    print("\n--- MENU ---")
    for k, (txt, _) in acciones.items():
        print(f" {k}. {txt}")
    print(" 0. Salir")
    op = input("Opción: ").strip()
    if op == "0":
        break
    if op in acciones:
        acciones[op][1]()
    else:
        print("Opción no válida")

con2.close()
