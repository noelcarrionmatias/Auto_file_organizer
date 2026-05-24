# Importar modulo OS para gestionar con los archivos
import os

# Define el directorio que se quiere organizar
carpeta = "C:\\Users\\BICAMANO\\Downloads"
carpeta = "C:\\Users\\noel_\\Downloads"

# Lista los elementos del directorio 
ficheros = os.listdir(carpeta)

for i in ficheros:
    # Imprime todos los elementos del directorio
    print(i)
    # Encuentra la ubicación del "." que separa el nombre del archivo y el formato

