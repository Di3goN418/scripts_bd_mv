# Configuración común de los scripts del proyecto.
# Si cambia la IP de un nodo, solo se modifica aquí.

NODO1_DSN = "192.168.56.10:1521/FREEPDB1"   # Nodo 1: tabla ALUMNOS
NODO2_DSN = "192.168.56.11:1521/FREEPDB1"   # Nodo 2: INSCRIPCIONES y CALIFICACIONES
DSN = NODO2_DSN                              # compatibilidad con los scripts del Nodo 2

SYSTEM_USER = "system"
SYSTEM_PASS = "CLAVE_SYSTEM"                 # no subir la clave real a GitHub

APP_USER = "escolar"
APP_PASS = "ClaveEscolar_123"
