import oracledb
import config

con = oracledb.connect(user=config.SYSTEM_USER, password=config.SYSTEM_PASS,
                       dsn=config.DSN)
cur = con.cursor()
cur.execute("GRANT CREATE PROCEDURE TO escolar")
con.close()
print("Permiso CREATE PROCEDURE otorgado a escolar")
