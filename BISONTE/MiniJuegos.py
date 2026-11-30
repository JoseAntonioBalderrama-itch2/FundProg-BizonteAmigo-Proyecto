import random
import pygame

OPCIONES = ["Piedra", "Papel", "Tijera"]


def _determinar_ganador(jugador, cpu):
    if jugador == cpu:
        return "Empate"
    if (
        (jugador == "Piedra" and cpu == "Tijera")
        or (jugador == "Papel" and cpu == "Piedra")
        or (jugador == "Tijera" and cpu == "Papel")
    ):
        return "Ganaste"
    return "Perdiste"


def _dibujar_ficha(pantalla, fuente_boton, x, y, opcion, color_borde):
    rect = pygame.Rect(x, y, 130, 110)
    pygame.draw.rect(pantalla, (45, 45, 60), rect, border_radius=10)
    pygame.draw.rect(pantalla, color_borde, rect, 3, border_radius=10)

    centro_x = rect.centerx
    centro_y = rect.centery - 10
    if opcion == "Piedra":
        pygame.draw.circle(pantalla, (170, 170, 185), (centro_x, centro_y), 24)
    elif opcion == "Papel":
        pygame.draw.rect(
            pantalla, (235, 235, 240), (centro_x - 18, centro_y - 24, 36, 46)
        )
    elif opcion == "Tijera":
        pygame.draw.line(
            pantalla,
            (210, 210, 220),
            (centro_x - 18, centro_y - 18),
            (centro_x + 18, centro_y + 18),
            5,
        )
        pygame.draw.line(
            pantalla,
            (210, 210, 220),
            (centro_x + 18, centro_y - 18),
            (centro_x - 18, centro_y + 18),
            5,
        )

    etiqueta = fuente_boton.render(opcion, True, (255, 255, 255))
    pantalla.blit(
        etiqueta, etiqueta.get_rect(center=(rect.centerx, rect.bottom - 18))
    )


def jugar_piedra_papel_tijera(pantalla, reloj):
    """Ejecuta el minijuego usando la ventana principal y devuelve True si ganó."""
    ancho, alto = pantalla.get_size()
    fuente_titulo = pygame.font.SysFont(None, 46)
    fuente_texto = pygame.font.SysFont(None, 32)
    fuente_boton = pygame.font.SysFont(None, 30)

    y_botones = alto - 120
    separacion = ancho // 3
    boton_piedra = pygame.Rect(separacion * 0 + (separacion - 150) // 2, y_botones, 150, 55)
    boton_papel = pygame.Rect(separacion * 1 + (separacion - 150) // 2, y_botones, 150, 55)
    boton_tijera = pygame.Rect(separacion * 2 + (separacion - 150) // 2, y_botones, 150, 55)
    boton_salir = pygame.Rect(20, alto - 50, 120, 35)

    botones = [
        ("Piedra", boton_piedra),
        ("Papel", boton_papel),
        ("Tijera", boton_tijera),
    ]

    puntos_jugador = 0
    puntos_cpu = 0
    eleccion_jugador = "-"
    eleccion_cpu = "-"
    resultado = "Elige una opcion para jugar"
    gano_partida = False

    en_minijuego = True
    while en_minijuego:
        reloj.tick(60)
        pantalla.fill((25, 25, 35))
        mouse_pos = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if boton_salir.collidepoint(event.pos):
                    en_minijuego = False
                else:
                    for opcion, rect in botones:
                        if rect.collidepoint(event.pos):
                            eleccion_jugador = opcion
                            eleccion_cpu = random.choice(OPCIONES)
                            resultado = _determinar_ganador(
                                eleccion_jugador, eleccion_cpu
                            )
                            if resultado == "Ganaste":
                                puntos_jugador += 1
                                gano_partida = True
                            elif resultado == "Perdiste":
                                puntos_cpu += 1

        titulo = fuente_titulo.render("Piedra, Papel o Tijera", True, (255, 255, 255))
        pantalla.blit(titulo, titulo.get_rect(center=(ancho // 2, 50)))

        marcador = fuente_texto.render(
            f"Tu: {puntos_jugador}   |   CPU: {puntos_cpu}", True, (200, 220, 255)
        )
        pantalla.blit(marcador, marcador.get_rect(center=(ancho // 2, 100)))

        centro_izq = ancho // 4 + 20
        centro_der = (ancho * 3) // 4 - 20

        lbl_tu = fuente_boton.render("Tu eleccion", True, (180, 255, 180))
        pantalla.blit(lbl_tu, lbl_tu.get_rect(center=(centro_izq, 170)))
        if eleccion_jugador in OPCIONES:
            _dibujar_ficha(
                pantalla, fuente_boton, centro_izq - 65, 195, eleccion_jugador, (0, 200, 120)
            )
        else:
            pygame.draw.rect(
                pantalla, (45, 45, 60), (centro_izq - 65, 195, 130, 110), border_radius=10
            )

        lbl_cpu = fuente_boton.render("CPU", True, (255, 180, 180))
        pantalla.blit(lbl_cpu, lbl_cpu.get_rect(center=(centro_der, 170)))
        if eleccion_cpu in OPCIONES:
            _dibujar_ficha(
                pantalla, fuente_boton, centro_der - 65, 195, eleccion_cpu, (220, 80, 80)
            )
        else:
            pygame.draw.rect(
                pantalla, (45, 45, 60), (centro_der - 65, 195, 130, 110), border_radius=10
            )

        color_res = (255, 255, 120)
        if resultado == "Ganaste":
            color_res = (80, 255, 120)
        elif resultado == "Perdiste":
            color_res = (255, 90, 90)

        txt_res = fuente_texto.render(resultado, True, color_res)
        pantalla.blit(txt_res, txt_res.get_rect(center=(ancho // 2, 370)))

        for opcion, rect in botones:
            hover = rect.collidepoint(mouse_pos)
            color_fondo = (70, 130, 220) if hover else (50, 90, 160)
            pygame.draw.rect(pantalla, color_fondo, rect, border_radius=8)
            pygame.draw.rect(pantalla, (255, 255, 255), rect, 2, border_radius=8)

            txt_btn = fuente_boton.render(opcion, True, (255, 255, 255))
            pantalla.blit(txt_btn, txt_btn.get_rect(center=rect.center))

        color_salir = (180, 70, 70) if boton_salir.collidepoint(mouse_pos) else (130, 50, 50)
        pygame.draw.rect(pantalla, color_salir, boton_salir, border_radius=6)
        pygame.draw.rect(pantalla, (255, 255, 255), boton_salir, 2, border_radius=6)
        txt_salir = fuente_boton.render("Volver", True, (255, 255, 255))
        pantalla.blit(txt_salir, txt_salir.get_rect(center=boton_salir.center))

        pygame.display.update()

    return gano_partida