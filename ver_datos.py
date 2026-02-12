from conexion import *
sql = """ select * from pacientes"""
cursor.execute(sql)
for dato in cursor:
    print(dato)