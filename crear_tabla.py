from conexion import *


#sql = """CREATE TABLE IF NOT EXISTS pacientes (
  #  id INT AUTO_INCREMENT PRIMARY KEY,
   # nombre VARCHAR(100),
   # apellido VARCHAR(100),
   # telefono VARCHAR(20),
   # direccion VARCHAR(255),
    #correo VARCHAR(150)
#)"""
#sql = """CREATE TABLE IF NOT EXISTS medico (
   # id INT AUTO_INCREMENT PRIMARY KEY,
   # nombre VARCHAR(100),
   # apellido VARCHAR(100),
   # especialidad VARCHAR(100),
   # telefono VARCHAR(20),
   # correo VARCHAR(150)
#)"""

#sql = """CREATE TABLE IF NOT EXISTS citas (
    #id INT AUTO_INCREMENT PRIMARY KEY,
    #paciente_id INT NOT NULL,
   # medico_id INT NOT NULL,
   # fecha DATE NOT NULL,
   # hora TIME NOT NULL,
   # FOREIGN KEY (paciente_id) REFERENCES pacientes(id),
   # FOREIGN KEY (medico_id) REFERENCES medico(id)
#) ENGINE=InnoDB;
#"""
#sql = """CREATE TABLE IF NOT EXISTS usuarios (
    #id INT AUTO_INCREMENT PRIMARY KEY,
    #email VARCHAR(150) UNIQUE NOT NULL,
   # password_hash VARCHAR(255) NOT NULL,
   # rol ENUM('medico','recepcionista') NOT NULL,
    #activo BOOLEAN DEFAULT TRUE,
    #fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
#);"""

sql  =""" CREATE TABLE IF NOT EXISTS recepcionista (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario_id INT UNIQUE,
    nombre VARCHAR(100),
    apellido VARCHAR(100),
    telefono VARCHAR(20),
    correo VARCHAR(150),
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
);"""

cursor.execute(sql)
conn.commit()
