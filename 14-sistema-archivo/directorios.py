import os, shutil

#crear carpeta ----   el . significa directorio actual
if not os.path.isdir("./mi_carpeta"):
    os.mkdir("./mi_carpeta")
else:
    print("el directorio ya existe")


"""
#copiar
ruta_original = "./mi_carpeta"
ruta_nueva = "./mi_carpeta_COPIADA"

shutil.copytree(ruta_original,ruta_nueva)
"""

"""
#eliminar carptea
os.rmdir('./mi_carpeta_COPIADA')
"""

#listar archivos de una carpeta

print("contenido de la carpeta: ")
contenido = os.listdir("./mi_carpeta")

for fichero in contenido:
    print("fichero:" + fichero)