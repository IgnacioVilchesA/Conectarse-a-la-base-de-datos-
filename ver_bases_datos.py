from conexion import conn , cursor # puedo importar la conexcion con conn y con *
#ver bases de datos 
#cursor.execute("show databases")

#for bd in cursor:
   # print(bd)

#conn.close()

cursor.execute("show tables")
for dato in cursor:
   print(dato)

#conn.close()