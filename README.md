# Auto_file_organizer

Script desarrollado en Python para organizar automáticamente los archivos del directorio **Descargas** según su extensión.

Compatible con Windows 11 y desarrollado usando Python 3.13.

---

## Características

- Organización automática de archivos por tipo.
- Clasificación mediante extensiones (.pdf, .jpg, .mp4, etc.).
- Creación automática de carpetas si no existen.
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
├── README.md

-- v1
Auto_file_organizer/
│
├── main.py
├── organizer.py
├── README.md
├── requirements.txt
└── folders/

--v2
Auto_file_organizer/
│
├── src/
│   ├── organizer.py
│   ├── config.py
│   └── utils.py
│
├── gui/
│   └── app.py
│
├── tests/
│
├── README.md
├── requirements.txt
└── main.py

---

## Funcionamiento

El script analiza los archivos presentes en el directorio de Descargas y los mueve automáticamente a carpetas organizadas por categoría.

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