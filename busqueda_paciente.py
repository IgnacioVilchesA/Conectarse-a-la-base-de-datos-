from conexion import *  
sql = """ select * from pacientes where id = 1 """
cursor.execute(sql)
print(cursor.fetchone())