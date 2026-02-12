from conexion import *
import bcrypt

sql = """INSERT INTO usuarios (email, password_hash, rol)
         VALUES (%s, %s, %s)"""

email = input("Ingrese su correo electrónico: ")
password = input("Ingrese su contraseña: ")
rol = input("Ingrese su rol (medico o recepcionista): ")

# 1) Hashear la contraseña
password_bytes = password.encode('utf-8')
salt = bcrypt.gensalt()
password_hash = bcrypt.hashpw(password_bytes, salt)

# 2) Verificar si el email ya existe
cursor.execute("SELECT id FROM usuarios WHERE email = %s", (email,))
usuario_existente = cursor.fetchone()

if usuario_existente:
    print("El usuario ya está registrado.")
else:
    # 3) Insertar usuario
    valores = (email, password_hash.decode('utf-8'), rol)
    cursor.execute(sql, valores)
    conn.commit()
    print("Usuario insertado correctamente.")