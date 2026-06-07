# =====================================================
# IMPORTACIONES
# =====================================================

# Clase principal de FastAPI para crear la aplicación web.
from fastapi import FastAPI, Request,Form

# Permite renderizar archivos HTML usando Jinja2.
from fastapi.templating import Jinja2Templates

# Permite servir archivos estáticos (CSS, JS, imágenes, etc.).
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
import csv
from pathlib import Path
# =====================================================
# CREACIÓN DE LA APLICACIÓN FASTAPI
# =====================================================

# Instancia principal de la aplicación.
app_mastra = FastAPI()


# =====================================================
# CONFIGURACIÓN DE ARCHIVOS ESTÁTICOS
# =====================================================

# Habilita el acceso a la carpeta "static".
#
# Ejemplo:
# static/
# ├── css/
# ├── js/
# └── imagenes/
#
# Desde HTML se accederá así:
# /static/css/estilos.css
# /static/imagenes/logo.png
#
app_mastra.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)


# =====================================================
# CONFIGURACIÓN DE PLANTILLAS HTML
# =====================================================

# Indica a Jinja2 dónde buscar los archivos HTML.
#
# Ejemplo:
# templates/
# ├── inicio.html
# ├── otra.html
# └── formulario.html
#
templates = Jinja2Templates(directory="templates")


# =====================================================
# RUTA PRINCIPAL
# =====================================================

@app_mastra.get("/")
def leer_raiz(request: Request):
    """
    Muestra la página principal de la aplicación.

    Esta función se ejecuta cuando el usuario accede a:

        http://localhost:5000/

    Args:
        request (Request):
            Objeto de solicitud HTTP requerido por Jinja2.

    Returns:
        TemplateResponse:
            Devuelve el archivo "inicio.html".
    """

    return templates.TemplateResponse(
        request=request,
        name="inicio.html"  # Página de inicio.
    )


# =====================================================
# RUTA OTRA
# =====================================================

@app_mastra.get("/otra")
def otra(request: Request):
    """
    Muestra la página 'otra.html'.

    Esta función se ejecuta cuando el usuario accede a:

        http://localhost:5000/otra

    Args:
        request (Request):
            Objeto de solicitud HTTP requerido por Jinja2.

    Returns:
        TemplateResponse:
            Devuelve el archivo "otra.html".
    """

    return templates.TemplateResponse(
        request=request,
        name="otra.html"  # Página secundaria.
    )


# =====================================================
# RUTA FORMULARIO
# =====================================================
# =====================================================
# RUTA FORMULARIO
# =====================================================

@app_mastra.get("/formulario")
def formulario(request: Request):
    """
    Muestra la página del formulario.

    Esta función se ejecuta cuando el usuario accede a:

        http://localhost:5000/formulario

    Args:
        request (Request):
            Objeto de solicitud HTTP requerido por Jinja2.

    Returns:
        TemplateResponse:
            Devuelve el archivo "formulario.html".
    """

    return templates.TemplateResponse(
        request=request,
        name="formulario.html"
    )
@app_mastra.post("/registrar")
def registrar(
    nombre: str = Form(...),
    apellido: str = Form(...),
    correo: str = Form(...),
    edad: int = Form(...),
    pais: str = Form(...),
    comentarios: str = Form(...)
):
    """
    Recibe los datos enviados desde el formulario.

    Además de mostrarlos por consola,
    los guarda en un archivo CSV.
    """

    print("\n==========================")
    print("DATOS RECIBIDOS")
    print("==========================")

    print(f"Nombre      : {nombre}")
    print(f"Apellido    : {apellido}")
    print(f"Correo      : {correo}")
    print(f"Edad        : {edad}")
    print(f"País        : {pais}")
    print(f"Comentarios : {comentarios}")

    # =====================================================
    # ARCHIVO CSV
    # =====================================================

    archivo_csv = Path("registros.csv")

    # Si el archivo no existe,
    # se escribirá la cabecera.
    archivo_nuevo = not archivo_csv.exists()

    with open(
        archivo_csv,
        mode="a",
        newline="",
        encoding="utf-8"
    ) as archivo:

        escritor = csv.writer(archivo)

        # Cabecera del archivo
        if archivo_nuevo:

            escritor.writerow([
                "nombre",
                "apellido",
                "correo",
                "edad",
                "pais",
                "comentarios"
            ])

        # Registro del usuario
        escritor.writerow([
            nombre,
            apellido,
            correo,
            edad,
            pais,
            comentarios
        ])

    # return {
    #     "mensaje": "Registro guardado correctamente",
    #     "nombre": nombre
    # }
    
    return RedirectResponse(
    url="/listado",
    status_code=303
)
    
    # =====================================================
# LISTADO DE REGISTROS
# =====================================================

@app_mastra.get("/listado")
def listado(request: Request):
    """
    Lee el archivo CSV y muestra todos los registros.
    """

    registros = []

    archivo_csv = Path("registros.csv")

    if archivo_csv.exists():

        with open(
            archivo_csv,
            mode="r",
            encoding="utf-8"
        ) as archivo:

            lector = csv.DictReader(archivo)

            for fila in lector:
                registros.append(fila)

    return templates.TemplateResponse(
        request=request,
        name="listado.html",
        context={
            "registros": registros
        }
    )
    
    
# =====================================================
# COMANDO PARA EJECUTAR LA APLICACIÓN
# =====================================================

# Ejecutar desde la terminal:
#
#? python -m uvicorn app_main_mastra:app_mastra --reload --port 5000
#!   python -m uvicorn app_main_mastra:app_mastra --reload --host 0.0.0.0 --port 5000
#! http://192.168.1.5:5000/formulario

# Explicación:
#
# python -m uvicorn
#     Ejecuta Uvicorn como módulo de Python.
#
# app_main_mastra
#     Nombre del archivo Python (sin .py).
#
# app_mastra
#     Nombre de la instancia FastAPI.
#
# --reload
#     Reinicia automáticamente el servidor al guardar cambios.
#
# --port 5000
#     Utiliza el puerto 5000.
# =====================================================


# =====================================================
# APUNTES HTML Y CSS
# =====================================================

# CLASES (class)
# -----------------------------------------------------
#
# HTML:
#
# <h1 class="titulo_principal">
#
# CSS:
#
# .titulo_principal{
#     color: blue;
#     font-size: 40px;
# }
#
# Las clases pueden reutilizarse en múltiples elementos.


# Ejemplo:
#
# <p class="texto">Hola</p>
# <p class="texto">Mundo</p>
# <p class="texto">FastAPI</p>
#
# Todos recibirán el mismo estilo definido en:
#
# .texto{
#     ...
# }


# IDs (id)
# -----------------------------------------------------
#
# HTML:
#
# <h1 id="titulo_unico">
#
# CSS:
#
# #titulo_unico{
#     color:red;
# }
#
# Un id debería utilizarse una sola vez por página.


# RESUMEN DE ATRIBUTOS
# -----------------------------------------------------
#
# class
#     Aplicar estilos CSS a varios elementos.
#
# id
#     Identificar un elemento único.
#
# name
#     Enviar datos de formularios al servidor.
#
# =====================================================