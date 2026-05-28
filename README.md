# Auto_file_organizer

Script en Python para organizar automáticamente los archivos del directorio elegido
según su extensión y fecha de edición.

Compatible con Windows 11 y desarrollado usando Python 3.13.

## Características

- Organización automática de archivos por tipo.
- Clasificación mediante extensiones (.pdf, .jpg, .mp4, etc.).
- Clasificación por última fecha de edición.
- Compatible con Windows 11.
- Código ligero y fácil de ampliar.

## Tecnologías utilizadas

- Python 3.13
- Librerías estándar:

  - os
  - shutil
  - mimetypes
  - datetime
  - time

## Estructura del proyecto

Auto_file_organizer/
│
├── main.py
├── README.md
└── src/
    └── organizer.py

## Funcionamiento

El script analiza los archivos presentes en el directorio a escoger.
Detecta automáticamente el formato del archivo o si es un directorio.
Mueve el archivo/directorio a carpetas organizadas, a escoger, según fecha de última edición y categoría. 
Genera registros en log.txt para consultar los cambios realizados y la fecha en que se han realizado.

En caso de conflicto:
  - En caso de que exista un archivo con el mismo nombre en el directorio de destino preguntará al usuario si se quiere reemplazar o no.
  - En caso de que no se quiera reemplazar el programa no hará nada.

Ejemplo:

Descargas/
├── documento.pdf  → Documentos/
├── foto.png       → Imágenes/
├── video.mp4      → Videos/
└── musica.mp3     → Música/

## Uso

 - Ejecutar el script: 
      python main.py
 - Introducir las rutas solicitadas: 
      directorio a organizar
      directorio destino (imágenes, música, documentos y video)
 - El programa organiza automáticamente los archivos.

## Próximas mejoras

-  Renombrar el archivo en caso de conflicto y no querer reemplazarlo.
-  Interfaz gráfica (GUI)
-  Ejecución como tarea programada
-  Empaquetado en archivo '.exe'

## Autor

NOEL CARRION
https://github.com/noelcarrionmatias