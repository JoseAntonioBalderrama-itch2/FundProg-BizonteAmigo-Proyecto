# Resumen: constantes del juego, 5 barras, catalogos desde JSON, imagenes de
# salas, botones cuadrados con imagen (almacenes por sala, tienda y monedas),
# rutas de sonidos y matriz decorativa.

import json

ANCHO = 610
ALTO = 800

# [ARREGLO] Valores RGB para colores de la interfaz.
NEGRO = (0, 0, 0)
BLANCO = (255, 255, 255)
GRIS_FONDO_BARRA = (75, 75, 75)
GRIS_ZONA_ICONO = (225, 225, 225)
ROJO = (220, 50, 50)
NARANJA = (240, 150, 30)
VERDE = (60, 200, 80)
AMARILLO = (245, 215, 50)
CELESTE = (70, 175, 240)
DORADO = (255, 210, 40)
PANEL_OSCURO = (32, 32, 38)

# [ARREGLO] Paleta inspirada en la imagen de referencia (magenta, morado, cian, lima, rojo).
COLORES_GLITCH_IMAGEN = [
    (255, 30, 120, 175),
    (168, 36, 255, 175),
    (0, 229, 255, 175),
    (230, 255, 25, 165),
    (255, 38, 38, 175),
]

# [ARREGLO] 5 barras verticales: comida, salud, diversion, energia y sanidad.
CONFIG_BARRAS = [
    ("comida", "COM", NARANJA, 0.008),
    ("salud", "SAL", ROJO, 0.005),
    ("diversion", "DIV", VERDE, 0.007),
    ("energia", "ENE", AMARILLO, 0.006),
    ("sanidad", "SAN", CELESTE, 0.005),
]

# [ARREGLO] Categorias de la tienda de comida.
CATEGORIAS_COMIDA = [
    "Saludables",
    "Comida Rapida",
    "Postres",
    "Bebidas",
]

# [ARREGLO] Imagenes de habitaciones (modo normal).
IMAGENES_SALAS = {
    "cocina": "COSINA.jpg",
    "laboratorio": "LABORATORIO.jpg",
    "sala": "SALA PRIN.jpg",
    "bano": "BAÑO.jpg",
    "dormitorio_encendido": "DORMITORIO.jpg",
    "dormitorio_apagado": "DORMIAPAGADO.jpg",
}

# [ARREGLO] Imagenes de habitaciones tras completar el easter egg y el glitch.
IMAGENES_SALAS_GLITCH = {
    "cocina": "Agonic.png",
    "laboratorio": "Agonic.png",
    "sala": "Agonic.png",
    "bano": "Agonic.png",
    "dormitorio_encendido": "Agonic.png",
    "dormitorio_apagado": "Agonic.png",
}

IMAGEN_BISONTE_NORMAL = "Bison.png"
IMAGEN_BISONTE_GLITCH = "the666.png"
IMAGEN_EASTER_FONDO = "inferno.png"
IMAGEN_MONEDA = "moneda.png"
IMAGEN_BOTON_TIENDA = "btn_tienda.png"

# [ARREGLO] Imagenes de botones de almacen por sala (cocina/refri, laboratorio, dormitorio/armario).
IMAGENES_BOTONES_ALMACEN = {
    "cocina": "btn_refri.png",
    "laboratorio": "btn_almacen_lab.png",
    "dormitorio": "btn_armario.png",
}

# [ARREGLO] Rutas de musica y efectos de sonido.
RUTAS_SONIDOS = {
    "musica_fondo": "Adopt.mp3",
    "comer": "Comer.mp3",
    "bebida": "Bebidas.mp3",
    "pocion": "Pocion.mp3",
    "jabon": "Jabon.mp3",
    "regadera": "Regadera.mp3",
    "abrir_tienda": "AbrirTienda.mp3",
    "tienda": "Tienda.mp3",
    "comprar": "Comprar.mp3",
    "armario": "Armario.mp3",
    "almacen": "Almacen.mp3",
    "lampara": "Lampara.mp3",
    "easter_musica": "ambience666.mp3",
    "easter_desbloqueo": "VenenoM.mp3",
    "easter_10s": "pou666.mp3",
    "easter_glitch": "EasterGlitch.mp3",
    "easter_perm_fondo": "Day666.mp3",
    "easter_perm_efecto": "Gritos.mp3",
}

# Extra de Python: json.load() lee catalogo.json y with cierra el archivo automaticamente.
try:
    with open("catalogo.json", "r", encoding="utf-8") as archivo_json:
        datos_catalogo = json.load(archivo_json)
except (FileNotFoundError, json.JSONDecodeError):
    datos_catalogo = {"alimentos": [], "pociones": [], "skins": []}

# [ARREGLO] Catalogos cargados desde JSON.
CATALOGO_ALIMENTOS = datos_catalogo.get("alimentos", [])
CATALOGO_POCIONES = datos_catalogo.get("pociones", [])
CATALOGO_SKINS = datos_catalogo.get("skins", [])

# [ARREGLO] Orden de las 5 habitaciones para cambiar con flechas < y >.
ORDEN_SALAS = [
    "cocina",
    "laboratorio",
    "sala",
    "bano",
    "dormitorio",
]

# [MATRIZ] Lista de listas (3x3) usada como estructura matricial.
MATRIZ_GRID_DECO = [
    [0, 1, 0],
    [1, 0, 1],
    [0, 1, 0],
]

# Posicion y tamano del cuadro arrastrable.
COMIDA_INICIAL_X = ANCHO // 2 - 50
COMIDA_INICIAL_Y = 580
COMIDA_ANCHO = 100
COMIDA_ALTO = 100