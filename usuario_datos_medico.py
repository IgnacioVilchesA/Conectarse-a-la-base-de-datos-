from conexion import *
sql = """
    INSERT INTO medico (nombre, apellido, especialidad, telefono, correo)
    VALUES (%s, %s, %s, %s, %s)
    """
nombre = input("Ingrese el nombre del medico: ")
apellido = input("ingrese el apellido del medico: ")
especialidad = input("ingrese la especialidad del medico: ")
telefono = input("ingrese el telefono del medico: ")
correo = input("ingrese el correo del medico: ")

valores = (nombre, apellido, especialidad, telefono, correo)
cursor.execute(sql, valores)
conn.commit() 
print("medico insertado correctamente ")
print(cursor.rowcount, "registro insertado")