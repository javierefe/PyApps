import mysql.connector

#conexion

database = mysql.connector.connect(
    host='localhost',
    user='root',
    passwd='',
    database='pruebas'
)

#la conexion ha sido correcta ?
#print(database)



cursor = database.cursor()
"""
#crear base de datos
cursor.execute("CREATE DATABASE IF NOT EXISTS pruebas")

cursor.execute("SHOW DATABASES")

for bd in cursor:
    print(bd)
"""

#crear tablas
cursor.execute("""
CREATE TABLE IF NOT EXISTS vehiculos(
id int(10) auto_increment not null,
marca varchar(40) not null,
modelo varchar(40) not null,
precio float(10,2) not null,
CONSTRAINT pk_vehiculo PRIMARY KEY(id)
)
""")

cursor.execute("SHOW TABLES")

for tb in cursor:
    print(tb)
    
cursor.execute("INSERT INTO vehiculos VALUES(null, 'Opel', 'Astra',18500)")

database.commit()