# Auto_file_organizer

Script desarrollado en Python para organizar automáticamente los archivos del directorio **Descargas**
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
  - pathlib

---

## Estructura del proyecto

-- v0
Auto_file_organizer/
│
├── main.py
├── organizer.py
└── README.md

---

## Funcionamiento

El script analiza los archivos presentes en el directorio de Descargas y los mueve automáticamente a carpetas organizadas según fecha de última edición y categoría. En caso de que exista un archivo con
el mismo nombre en el directorio de destino preguntará al usuario si se quiere reemplazar o renombrar.
En caso de que no se quiera renombrar ni reemplazar el programa no hará nada.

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

-  Interfaz gráfica (GUI)
-  Selección personalizada de carpetas
-  Empaquetado en archivo '.exe'

---

## Autor

NOEL CARRION
https://github.com/noelcarrionmatias