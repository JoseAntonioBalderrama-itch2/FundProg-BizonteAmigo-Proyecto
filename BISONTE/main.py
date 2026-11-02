import pygame

import Constantes

from Bizonte import Bizonte

pygame.init()

pantalla = pygame.display.set_mode((Constantes.ANCHO, Constantes.ALTO))

pygame.display.set_caption("Bizonte Amigo")

jugador = Bizonte(Constantes.ANCHO // 2, Constantes.ALTO // 2)

boton_comida = pygame.Rect(50, 500, 150, 60)

reloj = pygame.time.Clock()

run = True

while run:
    reloj.tick(60)

    pantalla.fill(Constantes.NEGRO)

    jugador.actualizar()

    mouse_pos = pygame.mouse.get_pos()

    if boton_comida.collidepoint(mouse_pos):
        color_boton = (0, 255, 0)
    else:
        color_boton = (0, 150, 0)

    pygame.draw.rect(pantalla, color_boton, boton_comida)
    pygame.draw.rect(pantalla, (255, 255, 255), boton_comida, 2)

    jugador.dibujar(pantalla)

    fondo_barra = pygame.Rect(250, 20, 300, 30)
    pygame.draw.rect(pantalla, (100, 100, 100), fondo_barra)

    ancho_vida = (jugador.salud / 100) * 300

    barra_vida = pygame.Rect(250, 20, ancho_vida, 30)
    pygame.draw.rect(pantalla, (255, 0, 0), barra_vida)

    pygame.draw.rect(pantalla, (255, 255, 255), fondo_barra, 2)

    accion = "ninguna"

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if boton_comida.collidepoint(event.pos):
                    accion = "comer"
                else:
                    accion = "mover"

    if accion == "comer":
        jugador.comer()
    elif accion == "mover":
        jugador.destino_x = event.pos[0]
        jugador.destino_y = event.pos[1]
    else:
        pass

    pygame.display.update()

pygame.quit()