import mysql.connector

conn =mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "",
    port = "3306",
    database ="salud_app"
)
cursor = conn.cursor()
