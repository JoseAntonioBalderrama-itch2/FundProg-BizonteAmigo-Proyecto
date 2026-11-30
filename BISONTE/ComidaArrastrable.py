# Resumen: cuadro arrastrable con imagen visible, contador xN, proximidad y
# bloqueo de re-agarre tras activar el easter egg.

import math
import pygame


class ComidaArrastrable:

    # [METODO] Inicializa posicion, tamano y estados booleanos.
    def __init__(self, x, y, ancho, alto):
        self.origen_x = x
        self.origen_y = y
        self.rect = pygame.Rect(x, y, ancho, alto)

        # [COSAS BOOLEANAS] Estados de arrastre, imagen y bloqueo de re-agarre.
        self.arrastrando = False
        self.tiene_imagen = False
        self.bloqueado_reagarre = False

        self.offset_x = 0
        self.offset_y = 0
        self.imagen_item = None
        self.ruta_actual = ""

    # [METODO] Carga la imagen del item para mostrarla bien visible.
    def establecer_imagen(self, ruta_imagen):

        # [IF] Evita recargar la misma imagen si ya esta cargada.
        if ruta_imagen == self.ruta_actual and (self.tiene_imagen or not ruta_imagen):
            return

        self.ruta_actual = ruta_imagen or ""
        self.tiene_imagen = False
        self.imagen_item = None

        # [IF] Intenta cargar la imagen indicada.
        if self.ruta_actual:
            try:
                img = pygame.image.load(self.ruta_actual).convert_alpha()
                self.imagen_item = pygame.transform.scale(
                    img, (self.rect.width - 10, self.rect.height - 10)
                )
                self.tiene_imagen = True
            except (pygame.error, FileNotFoundError):
                self.imagen_item = None
                self.tiene_imagen = False

    # [METODO] Inicia el arrastre si hay stock y no esta bloqueado por re-agarre.
    def iniciar_arrastre(self, pos_mouse, disponible=True):

        # [IF] Impide arrastrar si esta bloqueado o sin stock.
        if self.bloqueado_reagarre or not disponible:
            return False

        if self.rect.collidepoint(pos_mouse):
            self.arrastrando = True
            self.offset_x = self.rect.x - pos_mouse[0]
            self.offset_y = self.rect.y - pos_mouse[1]
            return True

        return False

    # [METODO] Actualiza la posicion siguiendo el mouse.
    def actualizar_arrastre(self, pos_mouse):

        # [IF] Solo mueve si esta arrastrando.
        if self.arrastrando:
            self.rect.x = pos_mouse[0] + self.offset_x
            self.rect.y = pos_mouse[1] + self.offset_y

    # [METODO] Devuelve el cuadro a su origen y detiene el arrastre.
    def volver_al_origen(self):
        self.arrastrando = False
        self.rect.topleft = (self.origen_x, self.origen_y)

    # [METODO] Comprueba cercania al centro del bisonte.
    def esta_cerca_del_bisonte(self, rect_bisonte, distancia_max=34):
        dx = self.rect.centerx - rect_bisonte.centerx
        dy = self.rect.centery - rect_bisonte.centery

        # Extra de matematica: math.hypot calcula la distancia directa entre centros.
        distancia = math.hypot(dx, dy)
        return distancia <= distancia_max

    # [METODO] Dibuja el cuadro con imagen visible o estado VACIO.
    def dibujar(self, ventana, fuente, nombre_item="", cantidad=None, es_herramienta=False):

        # [IF / ELSE] Cambia el color del borde al arrastrar.
        if self.arrastrando:
            color_borde = (0, 210, 0)
        else:
            color_borde = (40, 40, 40)

        esta_vacio = (not es_herramienta) and (
            cantidad is None or cantidad <= 0 or not nombre_item
        )

        color_fondo = (210, 205, 198) if esta_vacio else (255, 248, 220)
        pygame.draw.rect(ventana, color_fondo, self.rect, border_radius=12)
        pygame.draw.rect(ventana, color_borde, self.rect, width=3, border_radius=12)

        # [IF / ELSE] Muestra VACIO o la imagen/nombre del item.
        if esta_vacio:
            txt_vacio = fuente.render("VACIO", True, (100, 100, 100))
            ventana.blit(txt_vacio, txt_vacio.get_rect(center=self.rect.center))
        else:
            if self.tiene_imagen and self.imagen_item is not None:
                ventana.blit(self.imagen_item, (self.rect.x + 5, self.rect.y + 5))
            else:
                txt_nom = fuente.render(nombre_item[:11], True, (35, 35, 35))
                ventana.blit(
                    txt_nom,
                    txt_nom.get_rect(center=(self.rect.centerx, self.rect.centery)),
                )

            if not es_herramienta and cantidad is not None:
                badge = pygame.Rect(self.rect.right - 34, self.rect.bottom - 22, 30, 18)
                pygame.draw.rect(ventana, (35, 35, 35), badge, border_radius=5)
                txt_cant = fuente.render(f"x{cantidad}", True, (255, 255, 255))
                ventana.blit(txt_cant, txt_cant.get_rect(center=badge.center))