# Resumen: modulo principal del easter egg (pantalla 666, restauracion de
# musica principal al salir, cancelacion al activar el evento, fases de
# tiempo y delegacion de efectos visuales/UI a EfectosEasterEgg).

import pygame
import Constantes
from EfectosEasterEgg import EfectosEasterEgg


class EasterEgg:

    # [METODO] Inicializa estados, temporizadores, sonidos y submodulo de efectos.
    def __init__(self, ancho_ventana, alto_ventana, ruta_fondo):
        self.ancho_ventana = ancho_ventana
        self.alto_ventana = alto_ventana

        # [COSAS BOOLEANAS] Estados de control de un solo uso y cambio permanente.
        self.pantalla_secreta_activa = False
        self.pocion_oculta_desbloqueada = False
        self.pocion_oculta_comprada = False
        self.usado_una_vez = False
        self.aspecto_alterado_permanente = False
        self.evento_iniciado = False

        self.codigo_ingresado = ""
        self.fase = "ninguna"  # "espera_10s", "glitch_5s", "oscuridad_5s", "completado"
        self.tiempo_inicio_fase_ms = 0
        self.mensaje_desbloqueo = ""
        self.tiempo_mensaje_ms = 0

        self.shake_x = 0
        self.shake_y = 0
        self.efectos = EfectosEasterEgg()

        self.rect_codigo_666 = pygame.Rect(
            ancho_ventana // 2 - 170, alto_ventana // 2 - 35, 340, 74
        )
        self.boton_salir_secreto = pygame.Rect(ancho_ventana - 120, 24, 96, 38)

        try:
            img_sec = pygame.image.load(ruta_fondo).convert()
            self.fondo_secreto = pygame.transform.scale(
                img_sec, (ancho_ventana, alto_ventana)
            )
        except (pygame.error, FileNotFoundError):
            self.fondo_secreto = pygame.Surface((ancho_ventana, alto_ventana))
            self.fondo_secreto.fill((35, 10, 25))

    # [METODO] Silencia/detiene sonidos anteriores y reproduce musica secreta.
    def abrir_pantalla_secreta(self, fn_musica, ruta_musica_secreta):
        self.pantalla_secreta_activa = True
        self.codigo_ingresado = ""

        # Extra de Pygame: music.stop() detiene la pista anterior y mixer.pause() pausa canales.
        pygame.mixer.music.stop()
        pygame.mixer.pause()
        fn_musica(ruta_musica_secreta, volumen=0.5)

    # [METODO] Cierra pantalla secreta y reactiva la musica principal si aun no inicio el evento.
    def cerrar_pantalla_secreta(self, fn_musica, ruta_musica_principal, luz_encendida):
        self.pantalla_secreta_activa = False
        self.codigo_ingresado = ""
        pygame.mixer.music.stop()
        pygame.mixer.unpause()

        # [IF] Solo vuelve a sonar la musica principal si la luz esta encendida y el evento no inicio.
        if luz_encendida and (not self.evento_iniciado):
            fn_musica(ruta_musica_principal, volumen=0.4)

    # [METODO] Procesa eventos en pantalla secreta; al meter 666 sale y restaura musica principal.
    def manejar_eventos_secreto(
        self, eventos, fn_musica, ruta_musica_principal, luz_encendida, snd_desbloqueo, ahora_ms
    ):
        salir_app = False

        # [CICLO FOR] Recorre eventos en la pantalla secreta.
        for event in eventos:
            if event.type == pygame.QUIT:
                salir_app = True

                # [BREAK] Sale del ciclo al cerrar la ventana.
                break

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self.boton_salir_secreto.collidepoint(event.pos):
                    self.cerrar_pantalla_secreta(
                        fn_musica, ruta_musica_principal, luz_encendida
                    )

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:
                    self.codigo_ingresado = self.codigo_ingresado[:-1]
                elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):

                    # [IF / ELSE] Si el codigo es 666 desbloquea, vuelve y reactiva musica principal.
                    if self.codigo_ingresado == "666":
                        self.pocion_oculta_desbloqueada = True
                        self.cerrar_pantalla_secreta(
                            fn_musica, ruta_musica_principal, luz_encendida
                        )
                        self.mensaje_desbloqueo = "Has desbloqueado la pocion oculta"
                        self.tiempo_mensaje_ms = ahora_ms
                        if snd_desbloqueo is not None:
                            snd_desbloqueo.play()
                    else:
                        self.codigo_ingresado = ""
                else:
                    caracter = event.unicode
                    if caracter.isdigit() and len(self.codigo_ingresado) < 3:
                        self.codigo_ingresado += caracter

        return salir_app

    # [METODO] Dibuja la pantalla secreta con recuadro grande para el codigo 666.
    def dibujar_pantalla_secreta(self, ventana, fuente_tit, fuente_ui):
        ventana.blit(self.fondo_secreto, (0, 0))

        capa_oscura = pygame.Surface(
            (self.ancho_ventana, self.alto_ventana), pygame.SRCALPHA
        )
        capa_oscura.fill((10, 8, 18, 140))
        ventana.blit(capa_oscura, (0, 0))

        txt_enc = fuente_tit.render("ACCESO SECRETO", True, (255, 80, 110))
        ventana.blit(txt_enc, txt_enc.get_rect(center=(self.ancho_ventana // 2, 130)))

        txt_inst = fuente_ui.render(
            "Ingresa el codigo de 3 digitos y presiona ENTER:", True, Constantes.BLANCO
        )
        ventana.blit(
            txt_inst,
            txt_inst.get_rect(center=(self.ancho_ventana // 2, self.rect_codigo_666.y - 28)),
        )

        pygame.draw.rect(ventana, (25, 25, 32), self.rect_codigo_666, border_radius=12)
        pygame.draw.rect(
            ventana, (255, 80, 110), self.rect_codigo_666, width=3, border_radius=12
        )

        texto_visible = self.codigo_ingresado if self.codigo_ingresado else "___"
        txt_cod = fuente_tit.render(texto_visible, True, Constantes.BLANCO)
        ventana.blit(txt_cod, txt_cod.get_rect(center=self.rect_codigo_666.center))

        pygame.draw.rect(ventana, (180, 50, 65), self.boton_salir_secreto, border_radius=8)
        txt_salir = fuente_ui.render("Volver", True, Constantes.BLANCO)
        ventana.blit(txt_salir, txt_salir.get_rect(center=self.boton_salir_secreto.center))

    # [METODO] Activa el evento del easter egg una sola vez, cancela musica principal y reproduce 10s.
    def intentar_activar_secuencia(self, cuadro_arrastre, snd_10s, ahora_ms):
        cuadro_arrastre.bloqueado_reagarre = True

        # [IF] Solo ocurre una vez por partida y cancela la musica principal al activarse.
        if not self.usado_una_vez:
            self.usado_una_vez = True
            self.evento_iniciado = True
            self.fase = "espera_10s"
            self.tiempo_inicio_fase_ms = ahora_ms
            pygame.mixer.music.stop()
            if snd_10s is not None:
                snd_10s.play()

    # [METODO] Avanza fases: 10s audio -> 5s glitch+sonido glitch -> 5s oscuridad -> 2 sonidos permanentes.
    def actualizar_fases(
        self,
        ahora_ms,
        jugador,
        ruta_bisonte_glitch,
        snd_glitch,
        snd_perm_fondo,
        snd_perm_efecto,
    ):
        self.shake_x = 0
        self.shake_y = 0
        self.efectos.actualizar_temblor_ui(ahora_ms, self.aspecto_alterado_permanente)

        # [IF / ELIF] Transiciones temporales del easter egg.
        if self.fase == "espera_10s":
            if ahora_ms - self.tiempo_inicio_fase_ms >= 10000:
                self.fase = "glitch_5s"
                self.tiempo_inicio_fase_ms = ahora_ms
                if snd_glitch is not None:
                    snd_glitch.play()
        elif self.fase == "glitch_5s":
            pulso_x = ((ahora_ms * 37) % 33) - 16
            pulso_y = ((ahora_ms * 53) % 33) - 16
            self.shake_x = pulso_x
            self.shake_y = pulso_y

            if ahora_ms - self.tiempo_inicio_fase_ms >= 5000:
                self.shake_x = 0
                self.shake_y = 0
                self.fase = "oscuridad_5s"
                self.tiempo_inicio_fase_ms = ahora_ms
        elif self.fase == "oscuridad_5s":
            if ahora_ms - self.tiempo_inicio_fase_ms >= 5000:
                self.fase = "completado"
                self.aspecto_alterado_permanente = True
                jugador.cargar_apariencia(ruta_bisonte_glitch)

                # Reproduce los 2 sonidos al aplicarse los efectos permanentes (fondo + efecto combinado).
                if snd_perm_fondo is not None:
                    snd_perm_fondo.play(loops=-1)
                if snd_perm_efecto is not None:
                    snd_perm_efecto.play()

    # [METODO] Delega el dibujado de efectos de pantalla a EfectosEasterEgg.
    def dibujar_efectos_pantalla(self, ventana, ahora_ms):
        self.efectos.dibujar_efectos_pantalla(
            ventana, self.fase, self.aspecto_alterado_permanente, ahora_ms
        )

    # [METODO] Dibuja el aviso temporal al desbloquear la pocion oculta.
    def dibujar_mensaje_desbloqueo(self, ventana, fuente_ui, ahora_ms):
        if self.mensaje_desbloqueo:
            if ahora_ms - self.tiempo_mensaje_ms <= 3500:
                banner = pygame.Rect(65, 165, self.ancho_ventana - 130, 44)
                pygame.draw.rect(ventana, (25, 25, 35), banner, border_radius=10)
                pygame.draw.rect(ventana, Constantes.DORADO, banner, width=2, border_radius=10)
                txt_msg = fuente_ui.render(self.mensaje_desbloqueo, True, Constantes.BLANCO)
                ventana.blit(txt_msg, txt_msg.get_rect(center=banner.center))
            else:
                self.mensaje_desbloqueo = ""