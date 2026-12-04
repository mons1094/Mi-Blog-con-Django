# Mi Blog con Django

Aplicación web de blog desarrollada con **Django**, que permite listar publicaciones, ver el detalle de cada posteo y cargar imágenes asociadas a los artículos.

## Funcionalidades
* Listado de publicaciones (`lista_posts`).
* Vista detallada por publicación (`post_detail`) con autor, fecha, contenido e imagen opcional.
* Carga y visualización de imágenes mediante `ImageField` y `Pillow`.
* Administración de posts y usuarios desde el panel de Django (`/admin/`).

## Requisitos previos
* Python 3.x
* Entorno virtual (`venv`)

## Instalación y ejecución en local

1. Clonar el repositorio y entrar a la carpeta del proyecto:
   ```bash
   git clone <URL_DE_TU_REPO>
   cd <NOMBRE_DE_LA_CARPETA>

2. Crear y activar el entorno virtual:
   python -m venv venv
# En Windows PowerShell:
  venv\Scripts\activate

3. Instalar las dependencias:
    pip install -r requirements.txt

4. Aplicar migraciones y crear un superusuario (si es necesario):
   python manage.py makemigrations
   python manage.py migrate
   python manage.py createsuperuser

5. Iniciar el servidor de desarrollo:
   python manage.py runserver
   Abrir http://127.0.0.1:8000/ en el navegador.
