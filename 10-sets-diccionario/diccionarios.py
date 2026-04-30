"""
diccionario es un tipo de dato que almacena un conjunto de datos
En formato clave > valor
es parecido a un array asociativo o un objeto json
"""

personas = {
    "nombre":"Javier",
    "apellidos":"Flores",
    "web": "javier.com"
}
#print(type(personas))
print(personas["web"])


#klista con diccionario

contactos = [
    {
        'nombre':'Antonio',
        'email':'antonio@antonio.com'
    },
    {
        'nombre':'luis',
        'email':'luis@luis.com' 
    },
    {
        'nombre':'Salvador',
        'email':'salvador@salvador.com' 
    }
]
print(contactos[0]['email'])

print("\n")

for contacto in contactos:
    print(f"Nombre del contacto: {contacto['nombre']}")
    print(f"Email del contacto: {contacto['email']}")