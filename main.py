# Importar modulo 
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

# Definir variable "ficheros" sobre la que iterar
ficheros = os.listdir(directorio_organizar)

# Abrir archivo log.txt para almacenar la fecha y hora en que se inicia el proceso
file = open(r"C:\Users\BICAMANO\Documents\Auto_file_organizer\logs\log.txt","a")
file.write(f"\n\n-----{datetime.datetime.now()}------\n")


for i in ficheros:
    # Try / Except dentro de for para que siga con el bucle aunque encuentre un error
    try:
            # Variable que obtiene información del archivo
            info = os.stat(i)

            # Obtener los días desde la última modificación.
            # st_mtime da segundos desde 1970. Para pasar de segundos a dias formula = segundos/86400
            dias = (time.time() - info.st_mtime) / 86400 

            # Filtro: >30 dias antiguedad se mueven. El resto no.
            if dias > 1:

                print(f"{i} es antiguo")

                # mimetypes.guess_type obtiene una tupla con el tipo de archivo asignado a variable "tipo"
                tipo,_ = mimetypes.guess_type(i)

                # Filtro 2: Distingue el tipo de archivo y lo ubica en los directorios definidos
                if tipo is None:
                    print(f"{i} va en {documentos}") # Muestra que y a donde va
                    shutil.move(i,documentos) # Mueve el archivo a la carpeta destino
                    file.write(f"\n{directorio_organizar}\\{i} va a {documentos}") # Escribe en log.txt
                    
                elif tipo.startswith("image"):
                    print(f"{i} va en {images}")
                    shutil.move(i,images)
                    file.write(f"\n{directorio_organizar}\\{i} va a {images}")
                     
                elif tipo.startswith("video"):
                    print(f"{i} va en {videos}")
                    shutil.move(i,videos)
                    file.write(f"\n{directorio_organizar}\\{i} va a {videos}")
                     
                elif tipo.startswith("application"):
                    print(f"{i} va en {documentos}")
                    shutil.move(i,documentos) 
                    file.write(f"\n{directorio_organizar}\\{i} va a {documentos}")
                    
                elif tipo.startswith("audio"):
                    print(f"{i} va en {musica}")
                    shutil.move(i,musica)
                    file.write(f"\n{directorio_organizar}\\{i} va a {musica}")
                     
                else:
                    print(f"{i} no tiene destino")
            else:
                print(f"{i} es nuevo. No se mueve")

    # Manejo de error "shutil.Error". Por si hay un archivo con el mismo nombre en destino
    except shutil.Error as e:
        print(f"Error: {e}")

        # Preguntar si se quiere reemplazar el archivo ya existente en el directorio destino
            # reemplazar = si -> borrar archivo en destino y mover el archivo de origen
            # reemplazar = no -> no hace nada
        reemplazar = input("Quieres reemplazar el archivo ya existente?: (y/n)")
        if reemplazar == "y":
            if tipo is None:
                os.remove(os.path.join(documentos,i)) # Elimina el archivo en carpeta de destino
                shutil.move(i,documentos) # Mueve el archivo de origen a la carpeta destino
                file.write(f"\n{directorio_organizar}\\{i} va a {documentos}")

            elif tipo.startswith("image"):
                os.remove(os.path.join(images,i))
                shutil.move(i,images) 
                file.write(f"\n{directorio_organizar}\\{i} va a {images}")

            elif tipo.startswith("video"):
                os.remove(os.path.join(videos,i))
                shutil.move(i,videos)
                file.write(f"\n{directorio_organizar}\\{i} va a {videos}")

            elif tipo.startswith("application"):
                os.remove(os.path.join(documentos,i))
                shutil.move(i,documentos)
                file.write(f"\n{directorio_organizar}\\{i} va a {documentos}")

            elif tipo.startswith("audio"):
                os.remove(os.path.join(musica,i))
                shutil.move(i,musica)
                file.write(f"\n{directorio_organizar}\\{i} va a {musica}")

        else:
            pass

print("Proceso completado!")
file.close()



