# Importar modulo OS, SHUTIL para gestionar con los archivos
import os
import shutil
import mimetypes
import time
import datetime

# Define el directorio que se quiere organizar y los destinos
# directorio_organizar = r"C:\Users\BICAMANO\Downloads"
# documentos = r"C:\Users\BICAMANO\Documents"
# images = r"C:\Users\BICAMANO\Pictures"
# videos = r"C:\Users\BICAMANO\Videos"
# musica = r"C:\Users\BICAMANO\Music"

directorio_organizar = input(r"Introduce tu directorio a organizar: ")
documentos = r"C:\Users\BICAMANO\Downloads\prueba\documentos"
images = r"C:\Users\BICAMANO\Downloads\prueba\imagenes"
videos = r"C:\Users\BICAMANO\Downloads\prueba\video"
musica = r"C:\Users\BICAMANO\Downloads\prueba\musica"

# Cambio de directorio para mover archivos
os.chdir(directorio_organizar)

# Definir var ficheros sobre la que iterar
ficheros = os.listdir(directorio_organizar)

# Abrir archivo log.txt para almacenar información de los movimientos de archivos y la hora
file = open(r"C:\Users\BICAMANO\Documents\Auto_file_organizer\log.txt","a")
file.write(f"\n\n-----{datetime.datetime.now()}------\n")

# Bucle que inspecciona los elementos del directorio según su última modificación
for i in ficheros:
    # Try / Except dentro de for para que siga con el bucle aunque encuentre un error
    try:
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
                    print(f"{i} es otra cosa y se va a {documentos}") # Muestra que y a donde va
                    file.write(f"{directorio_organizar}\\{i} va a {documentos}") # Escribe en log.txt
                    shutil.move(i,documentos) # Mueve el archivo a la carpeta destino
                elif tipo.startswith("image"):
                    print(f"{i} va en {images}")
                    file.writelines(f"{directorio_organizar}\\{i} va a {images}")
                    shutil.move(i,images) 
                elif tipo.startswith("video"):
                    print(f"{i} va en {videos}")
                    file.writelines(f"{os.path(i)} va a {videos}")
                    shutil.move(i,videos) 
                elif tipo.startswith("application"):
                    print(f"{i} va en {documentos}")  
                    file.writelines(f"{directorio_organizar}\\{i} va a {documentos}")
                    shutil.move(i,documentos) 
                elif tipo.startswith("audio"):
                    print(f"{i} va en {musica}")
                    file.writelines(f"{directorio_organizar}\\{i} va a {musica}")
                    shutil.move(i,musica) 
                else:
                    print(f"{i} no tiene destino")
            else:
                print(f"{i} es nuevo.")

    # Manejo de error "shutil.Error"
    except shutil.Error as e:
        print(f"Error: {e}")

        # Preguntar si se quiere reemplazar el archivo ya existente en el directorio destino
            # En caso que no se quiera reemplazar:
            # En caso que no quiera reemplazarlo no hace nada
        reemplazar = input("Quieres reemplazar el archivo ya existente?: (y/n)")
        if reemplazar == "y":
            if tipo is None:
                os.remove(os.path.join(documentos,i)) # Elimina el archivo en carpeta de destino
                shutil.move(i,documentos) # Mueve el archivo a la carpeta destino
            elif tipo.startswith("image"):
                os.remove(os.path.join(images,i))
                shutil.move(i,images) 
            elif tipo.startswith("video"):
                os.remove(os.path.join(videos,i))
                shutil.move(i,videos) 
            elif tipo.startswith("application"):
                os.remove(os.path.join(documentos,i))
                shutil.move(i,documentos) 
            elif tipo.startswith("audio"):
                os.remove(os.path.join(musica,i))
                shutil.move(i,musica) 
        else:
            pass

print("Proceso completado!")
file.close()



