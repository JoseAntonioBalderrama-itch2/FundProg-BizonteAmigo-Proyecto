# Resumen: dibuja Tienda (con Desbloquear en "???" y Agotado tras comprar
# una sola vez la pocion oculta), Almacen y Armario.

import pygame
import Constantes


class SistemasPou:

    # [METODO] Inicializa dimensiones del panel emergente y boton cerrar.
    def __init__(self, ancho_ventana, alto_ventana):
        self.ancho_ventana = ancho_ventana
        self.alto_ventana = alto_ventana
        self.panel_rect = pygame.Rect(45, 130, ancho_ventana - 90, 420)
        self.boton_cerrar = pygame.Rect(
            self.panel_rect.right - 38, self.panel_rect.top + 10, 28, 28
        )

    # [METODO] Dibuja el marco base de un panel emergente.
    def _dibujar_marco(self, ventana, titulo, fuente_tit, fuente_ui):
        pygame.draw.rect(ventana, Constantes.PANEL_OSCURO, self.panel_rect, border_radius=14)
        pygame.draw.rect(ventana, Constantes.BLANCO, self.panel_rect, width=2, border_radius=14)

        txt_tit = fuente_tit.render(titulo, True, Constantes.BLANCO)
        ventana.blit(txt_tit, (self.panel_rect.x + 18, self.panel_rect.y + 14))

        pygame.draw.rect(ventana, (200, 60, 60), self.boton_cerrar, border_radius=6)
        txt_x = fuente_ui.render("X", True, Constantes.BLANCO)
        ventana.blit(txt_x, txt_x.get_rect(center=self.boton_cerrar.center))

    # [METODO] Dibuja la tienda segun sala, categoria y estados de la pocion oculta.
    def dibujar_tienda(
        self,
        ventana,
        sala_actual,
        categoria_activa,
        pocion_oculta_desbloqueada,
        pocion_oculta_comprada,
        fuente_tit,
        fuente_ui,
    ):
        botones_compra = []
        botones_cat = []
        boton_abrir_secreto = None

        # [SWITCH / MATCH-CASE] La tienda cambia segun la sala actual.
        match sala_actual:
            case "cocina":
                self._dibujar_marco(ventana, "TIENDA DE COMIDA", fuente_tit, fuente_ui)

                cat_x = self.panel_rect.x + 15
                cat_y = self.panel_rect.y + 48

                # [CICLO FOR] Dibuja botones de categorias de alimentos.
                for cat in Constantes.CATEGORIAS_COMIDA:
                    rect_cat = pygame.Rect(cat_x, cat_y, 122, 28)
                    color_cat = (240, 150, 30) if cat == categoria_activa else (70, 70, 80)
                    pygame.draw.rect(ventana, color_cat, rect_cat, border_radius=6)
                    pygame.draw.rect(ventana, Constantes.BLANCO, rect_cat, width=1, border_radius=6)

                    txt_c = fuente_ui.render(cat, True, Constantes.BLANCO)
                    ventana.blit(txt_c, txt_c.get_rect(center=rect_cat.center))
                    botones_cat.append((rect_cat, cat))
                    cat_x += 128

                items_filtrados = [
                    it for it in Constantes.CATALOGO_ALIMENTOS if it["categoria"] == categoria_activa
                ]
                self._dibujar_lista_items(
                    ventana,
                    items_filtrados,
                    "comida",
                    pocion_oculta_desbloqueada,
                    pocion_oculta_comprada,
                    fuente_ui,
                    botones_compra,
                    y_inicio=88,
                )

            case "laboratorio":
                self._dibujar_marco(ventana, "TIENDA DE POCIONES", fuente_tit, fuente_ui)
                boton_abrir_secreto = self._dibujar_lista_items(
                    ventana,
                    Constantes.CATALOGO_POCIONES,
                    "pocion",
                    pocion_oculta_desbloqueada,
                    pocion_oculta_comprada,
                    fuente_ui,
                    botones_compra,
                    y_inicio=60,
                )

            case "dormitorio":
                self._dibujar_marco(ventana, "TIENDA DEL DORMITORIO", fuente_tit, fuente_ui)
                aviso = fuente_ui.render("Tienda vacia por el momento.", True, Constantes.BLANCO)
                ventana.blit(aviso, (self.panel_rect.x + 20, self.panel_rect.y + 85))

            case _:
                self._dibujar_marco(ventana, "TIENDA", fuente_tit, fuente_ui)
                aviso = fuente_ui.render("No hay tienda en esta habitacion.", True, Constantes.BLANCO)
                ventana.blit(aviso, (self.panel_rect.x + 20, self.panel_rect.y + 80))

        return botones_cat, botones_compra, boton_abrir_secreto

    # [METODO] Dibuja filas de articulos, manejando "???" -> Desbloquear -> Comprar -> Agotado.
    def _dibujar_lista_items(
        self,
        ventana,
        lista_items,
        destino,
        pocion_oculta_desbloqueada,
        pocion_oculta_comprada,
        fuente_ui,
        botones_compra,
        y_inicio,
    ):
        y = self.panel_rect.y + y_inicio
        rect_secreto = None

        # [CICLO FOR] Recorre articulos del catalogo.
        for item in lista_items:
            if y + 44 > self.panel_rect.bottom - 12:

                # [BREAK] Detiene si excede la altura del panel.
                break

            es_item_oculto = item.get("oculta", False)
            es_oculta_sin_desbloquear = es_item_oculto and (not pocion_oculta_desbloqueada)
            nombre_mostrar = (
                item.get("nombre_secreto", "???") if es_oculta_sin_desbloquear else item["nombre"]
            )

            fila = pygame.Rect(self.panel_rect.x + 15, y, self.panel_rect.width - 30, 42)
            pygame.draw.rect(ventana, (52, 52, 62), fila, border_radius=8)

            zona_img = pygame.Rect(fila.x + 6, fila.y + 5, 32, 32)
            pygame.draw.rect(ventana, (220, 220, 220), zona_img, border_radius=5)

            if es_oculta_sin_desbloquear:
                txt_q = fuente_ui.render("?", True, Constantes.NEGRO)
                ventana.blit(txt_q, txt_q.get_rect(center=zona_img.center))
            else:
                ruta_img = item.get("imagen", "")
                if ruta_img:
                    try:
                        img_art = pygame.image.load(ruta_img).convert_alpha()
                        img_art = pygame.transform.scale(img_art, (28, 28))
                        ventana.blit(img_art, img_art.get_rect(center=zona_img.center))
                    except (pygame.error, FileNotFoundError):
                        pass

            # [IF / ELIF / ELSE] Segun estado de la pocion oculta: Desbloquear, Agotado o Comprar.
            if es_oculta_sin_desbloquear:
                txt_info = fuente_ui.render(nombre_mostrar, True, Constantes.BLANCO)
                ventana.blit(txt_info, (zona_img.right + 10, fila.y + 12))

                btn_acc = pygame.Rect(fila.right - 112, fila.y + 7, 102, 28)
                pygame.draw.rect(ventana, (165, 70, 210), btn_acc, border_radius=6)
                txt_btn = fuente_ui.render("Desbloquear", True, Constantes.BLANCO)
                ventana.blit(txt_btn, txt_btn.get_rect(center=btn_acc.center))
                rect_secreto = btn_acc
            elif es_item_oculto and pocion_oculta_comprada:
                txt_info = fuente_ui.render(
                    f"{nombre_mostrar}  (${item['precio']})", True, Constantes.BLANCO
                )
                ventana.blit(txt_info, (zona_img.right + 10, fila.y + 12))

                btn_agotado = pygame.Rect(fila.right - 98, fila.y + 7, 88, 28)
                pygame.draw.rect(ventana, (105, 105, 115), btn_agotado, border_radius=6)
                txt_btn = fuente_ui.render("Agotado", True, Constantes.BLANCO)
                ventana.blit(txt_btn, txt_btn.get_rect(center=btn_agotado.center))
            else:
                txt_info = fuente_ui.render(
                    f"{nombre_mostrar}  (${item['precio']})", True, Constantes.BLANCO
                )
                ventana.blit(txt_info, (zona_img.right + 10, fila.y + 12))

                btn_comp = pygame.Rect(fila.right - 98, fila.y + 7, 88, 28)
                pygame.draw.rect(ventana, (50, 185, 80), btn_comp, border_radius=6)
                txt_btn = fuente_ui.render("Comprar", True, Constantes.BLANCO)
                ventana.blit(txt_btn, txt_btn.get_rect(center=btn_comp.center))
                botones_compra.append((btn_comp, item, destino))

            y += 48

        return rect_secreto

    # [METODO] Dibuja el Almacen para elegir alimentos o pociones comprados.
    def dibujar_almacen(
        self, ventana, sala_actual, jugador, pocion_oculta_desbloqueada, fuente_tit, fuente_ui
    ):
        botones_sel = []

        # [IF / ELSE] Elige catalogo e inventario segun la sala actual.
        if sala_actual == "laboratorio":
            self._dibujar_marco(ventana, "ALMACEN DE POCIONES", fuente_tit, fuente_ui)
            catalogo = [
                it
                for it in Constantes.CATALOGO_POCIONES
                if (not it.get("oculta", False)) or pocion_oculta_desbloqueada
            ]
            inventario = jugador.inventario_pociones
        else:
            self._dibujar_marco(ventana, "ALMACEN", fuente_tit, fuente_ui)
            catalogo = Constantes.CATALOGO_ALIMENTOS
            inventario = jugador.inventario_comida

        comprados = [it for it in catalogo if inventario.get(it["id"], 0) > 0]

        # [IF / ELSE] Muestra aviso si esta vacio o lista los articulos con cantidad > 0.
        if len(comprados) == 0:
            msg = fuente_ui.render("Almacen vacio. Compra articulos en la Tienda.", True, Constantes.BLANCO)
            ventana.blit(msg, (self.panel_rect.x + 20, self.panel_rect.y + 80))
        else:
            y = self.panel_rect.y + 60

            # [CICLO FOR] Lista cada articulo comprado.
            for item in comprados:
                if y + 42 > self.panel_rect.bottom - 12:
                    break

                cant = inventario.get(item["id"], 0)
                fila = pygame.Rect(self.panel_rect.x + 15, y, self.panel_rect.width - 30, 38)
                pygame.draw.rect(ventana, (52, 52, 62), fila, border_radius=8)

                txt_it = fuente_ui.render(f"{item['nombre']}  x{cant}", True, Constantes.BLANCO)
                ventana.blit(txt_it, (fila.x + 14, fila.y + 10))

                btn_sel = pygame.Rect(fila.right - 98, fila.y + 5, 88, 28)
                pygame.draw.rect(ventana, (70, 135, 225), btn_sel, border_radius=6)
                txt_s = fuente_ui.render("Elegir", True, Constantes.BLANCO)
                ventana.blit(txt_s, txt_s.get_rect(center=btn_sel.center))

                botones_sel.append((btn_sel, item))
                y += 44

        return botones_sel

    # [METODO] Dibuja el Armario del dormitorio (vacio por ahora).
    def dibujar_armario(self, ventana, fuente_tit, fuente_ui):
        self._dibujar_marco(ventana, "ARMARIO", fuente_tit, fuente_ui)
        aviso = fuente_ui.render("Armario vacio por el momento.", True, Constantes.BLANCO)
        ventana.blit(aviso, (self.panel_rect.x + 20, self.panel_rect.y + 85))