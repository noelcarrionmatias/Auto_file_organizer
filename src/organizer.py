import os
import time
import shutil
import mimetypes

def directorio_correcto(directorio):
    if not os.path.isdir(directorio):
        print(f"La ruta {directorio} no es un directorio válido.")
        exit() # Para el programa para que no salte error

def directorios(documentos, image, video, musica):
    rutas = {"documentos" : documentos,
            "image" : image,
            "video" : video,
            "musica" : musica}
    for keys, values in rutas.items():
        directorio_correcto(values)
    return rutas

        
def antiguedad(archivo):
    # Variable que obtiene información del archivo
    info = os.stat(archivo)

    # Obtener los días desde la última modificación.
    # st_mtime da segundos desde 1970. Para pasar de segundos a dias formula = segundos/86400
    dias = (time.time() - info.st_mtime) / 86400 
    return dias

def tipo_archivo(archivo):
    tipo,_ = mimetypes.guess_type(archivo)
    return tipo

def destino(tipo, rutas):
    if tipo is None or tipo.startswith("application"):
        return rutas['documentos']
    elif tipo.startswith("image"):
        return rutas['image']
    elif tipo.startswith("video"):
        return rutas['video']
    elif tipo.startswith("audio"):
        return rutas['musica']
    else:
        return rutas['documentos']
    
def mover(archivo, destino):
    try:
        import shutil
        shutil.move(archivo,destino) # Mueve el archivo de origen a destino
        return "movido"
    except shutil.Error:
        return "error"

def reemplazar(archivo, destino):
    nombre = os.path.basename(archivo)
    os.remove(os.path.join(destino,nombre)) # Elimina el archivo en carpeta de destino
    shutil.move(archivo,destino) # Mueve el archivo de origen a destino


def registro_log(file, archivo, destino):
    file.write(f"\n{archivo} va a {destino}")
