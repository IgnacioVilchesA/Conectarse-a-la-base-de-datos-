from conexion import *

cursor. execute("CREATE DATABASE IF NOT EXISTS salud_app")
conn.commit()
conn.close()    