# Importar modulo OS, SHUTIL para gestionar con los archivos
import os
import shutil
import mimetypes
import time

# Define el directorio que se quiere organizar y los destinos
descargas = r"C:\Users\BICAMANO\Downloads"
documentos = r"C:\Users\BICAMANO\Documents"
images = r"C:\Users\BICAMANO\Pictures"
videos = r"C:\Users\BICAMANO\Videos"
musica = r"C:\Users\BICAMANO\Music"

# Cambio de directorio para mover archivos
ficheros = os.listdir(descargas)
os.chdir(descargas)

# Bucle que inspecciona los elementos del directorio según su última modificación
try:
    for i in ficheros:

        # Variable que obtiene información del archivo
        info = os.stat(i)

        # Obtener los días desde la última modificación.
        # st_mtime da segundos desde 1970. Para pasar de segundos a dias formula = segundos/86400
        dias = (time.time() - info.st_mtime) / 86400 

        # Filtro: >30 dias antiguedad se mueven. El resto no.
        if dias > 30:

            print(f"{i} es antiguo")
            # mimetypes.guess_tupe obtiene una tupla con el tipo de archivo a signado a variable "tipo"
            tipo,_ = mimetypes.guess_type(i)

            # Filtro 2: Distingue el tipo de archivo y lo ubica en los directorios definidos
            if tipo is None:
                print(f"{i} es otra cosa y se va a {documentos}")
                #shutil.move(i,documentos) #mueve
            elif tipo.startswith("image"):
                print(f"{i} va en {images}")
                shutil.move(i,images) #mueve
            elif tipo.startswith("video"):
                print(f"{i} va en {videos}")
                #shutil.move(i,videos) #mueve
            elif tipo.startswith("application"):
                print(f"{i} va en {documentos}")
                #shutil.move(i,documentos) #mueve
            elif tipo.startswith("audio"):
                print(f"{i} va en {musica}")
                #shutil.move(i,musica) #mueve
            else:
                print(f"{i} no tiene destino")
        else:
            print(f"{i} es nuevo.")

# Manejo de error "shutil.Error"
except shutil.Error as e:
    print(f"Error: {e}")

    # Preguntar si se quiere reemplazar el archivo ya existente en el directorio destino
    reemplazar = input("Quieres reemplazar el archivo?: (y/n)")
    if reemplazar == "y":
            if tipo is None:
                os.remove(documentos+"\\"+i)
                #shutil.move(i,documentos) #mueve
            elif tipo.startswith("image"):
                os.remove(images+"\\"+i)
                shutil.move(i,images) #mueve
            elif tipo.startswith("video"):
                os.remove(videos+"\\"+i)
                #shutil.move(i,videos) #mueve
            elif tipo.startswith("application"):
                os.remove(documentos+"\\"+i)
                #shutil.move(i,documentos) #mueve
            elif tipo.startswith("audio"):
                os.remove(musica+"\\"+i)
                #shutil.move(i,musica) #mueve
        
    # En caso que no se quiera reemplazar:
    # Preguntar si se quiere renombrar el archivo origen (mantiene el archivo en directorio destino)
    # En caso que no quiera reemplazarlo y no cambiar el nombre no hace nada



