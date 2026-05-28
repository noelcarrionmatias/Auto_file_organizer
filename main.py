# Importar modulo 
import os
import datetime
from src import organizer

directorio_organizar = input(r"Introduce tu directorio a organizar: ")
image = input(r"Introduce tu directorio de imagenes: ")
documentos = input(r"Introduce tu directorio de documentos: ")
video = input(r"Introduce tu directorio de videos: ")
musica = input(r"Introduce tu directorio de musica/audio: ")
rutas = organizer.directorios(documentos, image, video, musica)
log = input(r"Introduce la ubicación del log. Debe ser distinta al resto de directorios introducidos: )")

# Comprobación de que existe el directorio_organizar en el PC. 
organizer.directorio_correcto(directorio_organizar)
organizer.directorio_correcto(log)

# Definir variable "ficheros" sobre la que iterar
ficheros = os.listdir(directorio_organizar)

# Abrir archivo log.txt para almacenar la fecha y hora en que se inicia el proceso
with open(rf"{log}\\log.txt","a") as file:
    file.write(f"\n\n-----{datetime.datetime.now()}------\n")


    for i in ficheros:
        ruta_archivo = os.path.join(directorio_organizar,i)
        print(i)
        # Se definen las variables tipo y destino para cada archivo
        tipo = organizer.tipo_archivo(ruta_archivo)
        destino = organizer.destino(tipo, rutas)

        if organizer.antiguedad(ruta_archivo) > 0:

            # Variable que obtiene "movido" si se ha movido el archivo o "error" si no se ha podido mover
            resultado = organizer.mover(ruta_archivo,destino)

            # Si se mueve el archivo lo añade a log.
            if resultado == "movido":
                organizer.registro_log(file,ruta_archivo,destino)
            # Si no se mueve el archivo, pregunta si se reemplaza.
            else:
                reemplazo = input(f"{i} ya existe en {destino}. Quieres reemplazarlo?: (y/n)")
                reemplazo = reemplazo.lower()

                # Si se quiere reemplazar sigue y actualiza log. Sino no hay cambios.
                if reemplazo in ("y","yes"):
                    organizer.reemplazar(ruta_archivo, destino)
                    organizer.registro_log(file,ruta_archivo,destino)
print("Proceso completado.")




