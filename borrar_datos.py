from conexion import *
sql = """ delete from pacientes where id = 1 """
cursor.execute(sql)
conn.commit()
print("registro eliminado correctamente")