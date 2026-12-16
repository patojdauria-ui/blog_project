blog_project

Proyecto de blog hecho con Django, con una app llamada posts. Incluye plantillas con herencia (base.html), vistas, rutas con include() y archivos estáticos (CSS).

Trabajo de Coderhouse.

Autor: Patricio D'Auria
Repositorio: https://github.com/patojdauria-ui/blog_project
Requisitos
Python 3 instalado (verificar con python --version)
Git instalado (verificar con git --version)
Cómo ejecutar el proyecto

Seguir los pasos en orden, desde una terminal.

1. Clonar el repositorio
bash
git clone https://github.com/patojdauria-ui/blog_project.git
cd blog_project
2. Crear y activar el entorno virtual

Windows:

bash
python -m venv .venv
.venv\Scripts\activate

Mac / Linux:

bash
python3 -m venv .venv
source .venv/bin/activate

Cuando está activo, la terminal muestra (.venv) al principio de la línea.

3. Instalar las dependencias
bash
pip install -r requirements.txt
4. Aplicar las migraciones
bash
python manage.py migrate
5. Iniciar el servidor
bash
python manage.py runserver
6. Abrir en el navegador

Entrar a http://127.0.0.1:8000/

Para detener el servidor: Ctrl + C.

Estructura del proyecto
blog_project/
├── manage.py
├── requirements.txt
├── .gitignore
├── README.md
├── blog_project/          # Configuración del proyecto
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── posts/                 # App del blog
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── tests.py
    ├── urls.py
    ├── views.py
    ├── migrations/
    │   └── __init__.py
    ├── static/
    │   └── posts/
    │       └── css/
    │           └── estilos.css
    └── templates/
        └── posts/
            ├── base.html
            ├── inicio.html
            └── acerca.html
Páginas
Página	Ruta	Plantilla
Inicio	/	posts/templates/posts/inicio.html
Acerca de	/acerca/	posts/templates/posts/acerca.html

Ambas plantillas heredan de base.html con {% extends %}.

Evidencias por criterio

Cómo verificar cada punto de la consigna:

Criterio	Dónde se cumple	Cómo verificarlo
Proyecto Django creado (blog_project)	manage.py, carpeta blog_project/	Ejecutar python manage.py check: no debe mostrar errores
App posts creada y registrada	Carpeta posts/, INSTALLED_APPS en blog_project/settings.py	Abrir settings.py y buscar 'posts' en INSTALLED_APPS
.gitignore configurado	.gitignore	git status no debe mostrar .venv/, __pycache__/ ni db.sqlite3
requirements.txt con las dependencias	requirements.txt	pip install -r requirements.txt instala Django sin errores
README.md con instrucciones de ejecución	Este archivo	Seguir la sección "Cómo ejecutar el proyecto" desde cero
Repositorio público en GitHub	https://github.com/patojdauria-ui/blog_project	Abrir el enlace sin iniciar sesión
Templates con herencia	posts/templates/posts/base.html, inicio.html, acerca.html	Las páginas se ven con el mismo encabezado y estructura de base.html
Vistas con render()	posts/views.py	Las rutas cargan sus páginas en el navegador
URLs con include()	blog_project/urls.py y posts/urls.py	Navegar a / y a /acerca/
Archivos estáticos (CSS)	posts/static/posts/css/estilos.css	La página se ve con estilos al correr el servidor



## Panel de administración

1. Aplicar migraciones: `python manage.py migrate`
2. Crear un superusuario: `python manage.py createsuperuser`
3. Iniciar el servidor: `python manage.py runserver`
4. Entrar a http://127.0.0.1:8000/admin/ con ese usuario y cargar posts.

Solo se muestran en el sitio (http://127.0.0.1:8000/posts/) los posts con estado **Publicado**.

## CRUD de posts con imágenes (Preentrega 10)

### Operaciones disponibles

- Listar: `/posts/`
- Ver detalle: `/posts/<id>/`
- Crear: `/posts/crear/`
- Editar: `/posts/<id>/editar/`
- Eliminar (con confirmación): `/posts/<id>/eliminar/`

### Manejo de imágenes

- El modelo `Post` tiene un campo `imagen` (`ImageField`, opcional).
- Dependencia nueva: Pillow, incluida en `requirements.txt`.
- `settings.py` define `MEDIA_URL` y `MEDIA_ROOT`. Las imágenes se guardan en `media/posts/`.
- `blog_project/urls.py` sirve los archivos media cuando `DEBUG = True`.
- El formulario usa `enctype="multipart/form-data"` y las vistas reciben `request.FILES`.

### Cómo probar la carga de imágenes

1. Instalar dependencias con `pip install -r requirements.txt`.
2. Aplicar migraciones con `python manage.py migrate`.
3. Iniciar el servidor con `python manage.py runserver`.
4. Entrar a `/posts/crear/`, completar el formulario, elegir una imagen y guardar.