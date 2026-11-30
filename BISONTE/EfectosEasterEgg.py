# Resumen: modulo separado para los efectos visuales y de jugabilidad del
# easter egg (paleta glitch de la imagen, tono demoniaco en UI/objetos,
# pantalla tenue, temblor leve permanente sin mover al bisonte y caida mas
# rapida de estadisticas).

import pygame
import Constantes


class EfectosEasterEgg:

    # [METODO] Inicializa offsets de temblor y multiplicador de estadisticas.
    def __init__(self):
        self.temblor_ui_x = 0
        self.temblor_ui_y = 0
        self.multiplicador_caida_base = 1.65

    # [METODO] Calcula el temblor leve permanente para UI y objetos cuando el modo permanente esta activo.
    def actualizar_temblor_ui(self, ahora_ms, activo_permanente):
        if activo_permanente:
            self.temblor_ui_x = (((ahora_ms * 19) % 5) - 2)
            self.temblor_ui_y = (((ahora_ms * 29) % 5) - 2)
        else:
            self.temblor_ui_x = 0
            self.temblor_ui_y = 0

    # [METODO] Devuelve el multiplicador de caida de barras (mas rapido tras el easter egg).
    def obtener_multiplicador_caida(self, activo_permanente):
        if activo_permanente:
            return self.multiplicador_caida_base
        return 1.0

    # [METODO] Convierte un color RGB a tono demoniaco cuando el efecto permanente esta activo.
    def color_demoniaco_o_normal(self, color_normal, activo_permanente):
        if not activo_permanente:
            return color_normal
        r = max(25, int(color_normal[0] * 0.55) + 45)
        g = max(8, int(color_normal[1] * 0.15))
        b = max(12, int(color_normal[2] * 0.25) + 15)
        return (min(255, r), min(255, g), min(255, b))

    # [METODO] Aplica un velo o tinte demoniaco sobre un rectangulo de interfaz o herramienta.
    def aplicar_tinte_demoniaco(self, superficie, rect_destino, activo_permanente, alfa=75):
        if activo_permanente:
            capa = pygame.Surface((rect_destino.width, rect_destino.height), pygame.SRCALPHA)
            capa.fill((135, 10, 28, alfa))
            superficie.blit(capa, rect_destino.topleft)

    # [METODO] Dibuja el glitch con colores de la imagen, oscuridad de 5s o pantalla tenue permanente.
    def dibujar_efectos_pantalla(self, ventana, fase, activo_permanente, ahora_ms):
        # [IF / ELIF] Selecciona el efecto visual segun la fase o estado permanente.
        if fase == "glitch_5s":
            num_colores = len(Constantes.COLORES_GLITCH_IMAGEN)

            # [CICLO FOR] Dibuja franjas con los colores neon/oscuros de la imagen adjuntada.
            for g in range(28):
                gy = (g * 29 + (ahora_ms // 5)) % Constantes.ALTO
                gx = ((g * 97 + (ahora_ms * 3)) % 220) - 110
                alto_franja = 10 + ((g * 7) % 18)
                color_g = Constantes.COLORES_GLITCH_IMAGEN[g % num_colores]
                franja = pygame.Surface((Constantes.ANCHO, alto_franja), pygame.SRCALPHA)
                franja.fill(color_g)
                ventana.blit(franja, (gx, gy))

            # [CICLO FOR] Dibuja bloques desplazados tipo ojos neon y sombras oscuras.
            for b in range(16):
                bx = ((b * 131 + (ahora_ms * 5)) % (Constantes.ANCHO - 84))
                by = ((b * 89 + (ahora_ms * 2)) % (Constantes.ALTO - 42))
                bloque = pygame.Surface((84, 28), pygame.SRCALPHA)
                if b % 2 == 0:
                    c_bloque = Constantes.COLORES_GLITCH_IMAGEN[(b + 1) % num_colores]
                    bloque.fill(c_bloque)
                else:
                    bloque.fill((8, 8, 12, 185))
                ventana.blit(bloque, (bx, by))

        elif fase == "oscuridad_5s":
            pantalla_negra = pygame.Surface((Constantes.ANCHO, Constantes.ALTO))
            pantalla_negra.fill((0, 0, 0))
            ventana.blit(pantalla_negra, (0, 0))

        elif activo_permanente:
            # Pantalla tenue (ligeramente oscura pero visible) en el modo permanente.
            velo_tenue = pygame.Surface((Constantes.ANCHO, Constantes.ALTO), pygame.SRCALPHA)
            velo_tenue.fill((12, 6, 18, 65))
            ventana.blit(velo_tenue, (0, 0))