from conexion import *
sql = """ insert into pacientes (nombre , apellido , telefono , direccion , correo) values (%s,%s,%s,%s,%s)"""
valores = [('Juan', 'Pérez', '987654321', 'Av. Providencia 123', 'juan.perez@email.com'),
('María', 'González', '912345678', 'Calle Los Olmos 456', 'maria.gonzalez@email.com'),
('Carlos', 'Rojas', '998877665', 'Pasaje Central 789', 'carlos.rojas@email.com'),
('Ana', 'Martínez', '934567890', 'Av. Las Condes 321', 'ana.martinez@email.com'),
('Luis', 'Soto', '955443322', 'Calle Arauco 654', 'luis.soto@email.com'),
('Camila', 'Herrera', '976543210', 'Av. Independencia 147', 'camila.herrera@email.com'),
('Pedro', 'Muñoz', '988112233', 'Calle San Martín 258', 'pedro.munoz@email.com'),
('Fernanda', 'Vargas', '966778899', 'Av. Apoquindo 369', 'fernanda.vargas@email.com'),
('Diego', 'Castro', '944556677', 'Pasaje Los Pinos 159', 'diego.castro@email.com'),
('Valentina', 'Silva', '933221100', 'Calle Prat 753', 'valentina.silva@email.com'),
]
cursor.executemany(sql , valores)
conn.commit()
conn.close()
print(cursor.rowcount , "registros insertados")