#importar modulo
import sqlite3

#conexion
conexion = sqlite3.connect('19-bases-datos/pruebas.db')

#crear cursor
cursor = conexion.cursor()
 
# #crear tabla
cursor.execute("CREATE TABLE IF NOT EXISTS productos("+
"id INTEGER PRIMARY KEY AUTOINCREMENT, "+
"titulo varchar(255), "+
"descripcion text, "+
"precio int(255)"+
")")

#GUARDAR CAMBIOS
conexion.commit()

#insertar datos
cursor.execute("INSERT INTO productos VALUES (null,'primer producto','descripcion de mi producto',550)")
conexion.commit()

#listar datos
cursor.execute("SELECT * FROM productos")
productos = cursor.fetchall()

print(productos)

#cerrar conexion
conexion.close()

