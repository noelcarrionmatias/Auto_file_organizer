# Auto_file_organizer

Script desarrollado en Python para organizar automáticamente los archivos del directorio elegido
según su extensión y fecha de edición.

Compatible con Windows 11 y desarrollado usando Python 3.13.

---

## Características

- Organización automática de archivos por tipo.
- Clasificación mediante extensiones (.pdf, .jpg, .mp4, etc.).
- Clasificación por última fecha de edición.
- Compatible con Windows 11.
- Código ligero y fácil de ampliar.

---

## Tecnologías utilizadas

- Python 3.13
- Librerías estándar:

  - os
  - shutil
  - mimetypes
  - datetime
  - time

---

## Estructura del proyecto

-- v0
Auto_file_organizer/
│
├── main.py
├── organizer.py
├── log.txt
└── README.md

---

## Funcionamiento

El script analiza los archivos presentes en el directorio a escoger y los mueve automáticamente a carpetas organizadas según fecha de última edición y categoría. En caso de que exista un archivo con
el mismo nombre en el directorio de destino preguntará al usuario si se quiere reemplazar o no.
En caso de que no se quiera reemplazar el programa no hará nada.
El script genera registros en log.txt para consultar los cambios realizados y la fecha en que se han realizado.

Ejemplo:

Descargas/
│
├── documento.pdf  → Documentos/
├── foto.png       → Imágenes/
├── video.mp4      → Videos/
└── musica.mp3     → Música/

---

## Requisitos

* Python 3.13 o superior
* Windows 11

---

## Próximas mejoras

-  Renombrar (pregunta) el archivo en caso de no querer reemplazarlo.
-  Interfaz gráfica (GUI)
-  Empaquetado en archivo '.exe'

---

## Autor

NOEL CARRION
https://github.com/noelcarrionmatias