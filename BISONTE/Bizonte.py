# Resumen: clase del bisonte con 5 barras, multiplicador de caida de
# estadisticas, pociones exclusivas y cambio de aspecto.

import pygame


class Bizonte:

    # [METODO] Inicializa tamano, posicion, monedas (500), barras y estados.
    def __init__(self, x, y, ruta_imagen="Bison.png"):
        self.forma = pygame.Rect(0, 0, 255, 255)
        self.forma.center = (x, y)
        self.pos_x = float(x)
        self.pos_y = float(y)

        self.monedas = 500
        self.experiencia = 0
        self.racha_comida_rapida = 0

        # [COSAS BOOLEANAS] Controlan carga de imagen y luz encendida en dormitorio.
        self.tiene_imagen = False
        self.luz_encendida = True

        self.skin_actual = "clasico"
        self.skins_desbloqueadas = ["clasico"]

        # [ARREGLO] Inventarios finitos (inician vacios).
        self.inventario_comida = {}
        self.inventario_pociones = {}

        self.cargar_apariencia(ruta_imagen)

        # [ARREGLO] Claves y valores de las 5 barras (0 a 100).
        self.claves_barras = ["comida", "salud", "diversion", "energia", "sanidad"]
        self.valores = {
            "comida": 100.0,
            "salud": 100.0,
            "diversion": 100.0,
            "energia": 100.0,
            "sanidad": 100.0,
        }

    # [METODO] Carga o actualiza la imagen del bisonte (normal o glitch).
    def cargar_apariencia(self, ruta_imagen):
        try:
            imagen_cargada = pygame.image.load(ruta_imagen).convert_alpha()
            self.imagen = pygame.transform.scale(
                imagen_cargada, (self.forma.width, self.forma.height)
            )
            self.tiene_imagen = True
        except (pygame.error, FileNotFoundError):
            self.imagen = pygame.Surface(
                (self.forma.width, self.forma.height), pygame.SRCALPHA
            )
            pygame.draw.rect(
                self.imagen, (120, 80, 50), self.imagen.get_rect(), border_radius=20
            )
            self.tiene_imagen = False

    # [METODO] Mantiene al bisonte fijo en su posicion.
    def fijar_en_centro(self, x, y):
        self.pos_x = float(x)
        self.pos_y = float(y)
        self.forma.center = (int(self.pos_x), int(self.pos_y))

    # [METODO] Baja las 5 barras aplicando multiplicador si corresponde.
    def actualizar_barras(self, config_barras, multiplicador_caida=1.0):

        # [CICLO FOR] Recorre cada barra configurada.
        for clave, _etiqueta, _color, velocidad in config_barras:

            # [IF] Verifica existencia y limita el rango de 0 a 100.
            if clave in self.valores:
                self.valores[clave] -= velocidad * multiplicador_caida

                if self.valores[clave] < 0.0:
                    self.valores[clave] = 0.0
                elif self.valores[clave] > 100.0:
                    self.valores[clave] = 100.0

    # [METODO] Compra un articulo con stock infinito si alcanza el saldo.
    def comprar_item(self, item, destino="comida"):
        precio = item["precio"]

        # [IF / ELSE] Valida saldo antes de descontar monedas.
        if self.monedas >= precio:
            self.monedas -= precio
            item_id = item["id"]

            if destino == "comida":
                self.inventario_comida[item_id] = self.inventario_comida.get(item_id, 0) + 1
            elif destino == "pocion":
                self.inventario_pociones[item_id] = self.inventario_pociones.get(item_id, 0) + 1
            elif destino == "skin":
                if item_id not in self.skins_desbloqueadas:
                    self.skins_desbloqueadas.append(item_id)
                self.skin_actual = item_id

            return True

        return False

    # [METODO] Consume 1 unidad del alimento elegido y aplica su efecto.
    def consumir_comida(self, item):
        if item is None:
            return False

        item_id = item["id"]
        cantidad = self.inventario_comida.get(item_id, 0)

        # [IF] Si no hay cantidad disponible, no suma ni resta nada.
        if cantidad <= 0:
            return False

        self.inventario_comida[item_id] = cantidad - 1
        self.valores["comida"] += item.get("hambre", 0.0)
        self.valores["salud"] += item.get("salud", 0.0)
        self.valores["diversion"] += item.get("diversion", 0.0)
        self.valores["energia"] += item.get("energia", 0.0)
        self.experiencia += item.get("exp", 0)

        if item.get("tipo") == "rapida":
            self.racha_comida_rapida += 1
            if self.racha_comida_rapida >= 3:
                self.valores["salud"] -= 4.0
        else:
            self.racha_comida_rapida = 0

        self._limitar_barras()
        print("El bisonte comio")
        return True

    # [METODO] Consume 1 pocion: cada pocion afecta EXCLUSIVAMENTE su seccion asignada.
    def consumir_pocion(self, item):
        if item is None or item.get("oculta", False):
            return False

        item_id = item["id"]
        cantidad = self.inventario_pociones.get(item_id, 0)

        # [IF] Solo aplica si hay pociones disponibles.
        if cantidad <= 0:
            return False

        self.inventario_pociones[item_id] = cantidad - 1
        barra_objetivo = item.get("efecto_barra", "")
        monto = float(item.get("cantidad_efecto", 0.0))

        # [SWITCH / MATCH-CASE] Aplica el aumento SOLO a la barra correspondiente.
        match barra_objetivo:
            case "salud":
                self.valores["salud"] += monto
            case "energia":
                self.valores["energia"] += monto
            case "diversion":
                self.valores["diversion"] += monto
            case _:
                pass

        self.experiencia += item.get("exp", 0)
        self._limitar_barras()
        return True

    # [METODO] Sube la barra de sanidad/higiene al frotar jabon o regadera.
    def limpiar_con_herramienta(self, incremento=0.45):
        self.valores["sanidad"] += incremento
        self._limitar_barras()

    # [METODO] Limita todas las barras entre 0.0 y 100.0.
    def _limitar_barras(self):

        # [CICLO FOR] Recorre las claves de barras.
        for clave in self.claves_barras:
            if self.valores[clave] < 0.0:
                self.valores[clave] = 0.0
            elif self.valores[clave] > 100.0:
                self.valores[clave] = 100.0

    # [METODO] Dibuja al bisonte y tinte visual si tiene skin activa.
    def dibujar(self, ventana):
        ventana.blit(self.imagen, self.forma.topleft)

        # [IF] Aplica tinte de color de skin si se selecciono otra skin.
        if self.skin_actual != "clasico":
            tinte = pygame.Surface((self.forma.width, self.forma.height), pygame.SRCALPHA)
            if self.skin_actual == "bosque":
                tinte.fill((55, 165, 85, 55))
            elif self.skin_actual == "dorado":
                tinte.fill((245, 200, 40, 65))
            ventana.blit(tinte, self.forma.topleft)