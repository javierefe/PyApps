from io import open #para trabajar con ficheros de python
import pathlib #para sacar la ruta absoluta
import shutil #copiar archivos


#abrir archivo

"""

FUNCIONA CON VISUAL <---- ESTE BLOQUE
ruta = str(pathlib.Path().absolute()) + "/14-sistema-archivo/fichero_texto.txt"
#print(ruta)

#a+  es el permiso 
archivo = open(ruta, "a+")
#rint(type(archivo))

#escribir
archivo.write("*que fue manolo*\n")

#cerra archivo
archivo.close()

#abrir archivo   permiso r: lectura
ruta = str(pathlib.Path().absolute()) + "/14-sistema-archivo/fichero_texto.txt"
archivo_lectura = open(ruta, "r")

#leer contenido
#contenido = archivo_lectura.read()
#print(contenido)

#leer contenido y guaradrlo en una lista
lista = archivo_lectura.readlines()
archivo_lectura.close()

for elemento in lista:
    print("- " + elemento.upper())

"""


"""

#copiar archivo
ruta_original = str(pathlib.Path().absolute()) + "/14-sistema-archivo/fichero_texto.txt"
ruta_nueva = str(pathlib.Path().absolute()) + "/14-sistema-archivo/fichero_copiado.txt"
ruta_alternativa = str(pathlib.Path().absolute()) + "/07-ejercicios/fichero-copiado2.txt"
#shutil.copyfile(ruta_original, ruta_nueva)
shutil.copyfile(ruta_original, ruta_alternativa)
#print(ruta_alternativa)


#mover archivo // renombrar

ruta_original = str(pathlib.Path().absolute()) + "/14-sistema-archivo/fichero_texto.txt"
ruta_nueva = str(pathlib.Path().absolute()) + "/14-sistema-archivo/fichero_texto_NUEVA.txt"
shutil.move(ruta_original, ruta_nueva)
"""


#ELIMINAR
import os
"""
ruta_nueva = str(pathlib.Path().absolute()) + "/14-sistema-archivo/fichero_copiado.txt"

os.remove(ruta_nueva)
"""
import os.path

#print(os.path.abspath("/")) es lo mismo que  pathlib.Path().absolute()
#print(os.path.abspath("./"))

#print(pathlib.Path().absolute())
ruta_comprobar =  os.path.isfile(os.path.abspath("./") + "/fichero_texto.txt")
if ruta_comprobar:
    print("el archivo existe")
else:
    print("el archivo no existe")


