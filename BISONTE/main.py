# Resumen: bucle principal limpio con 5 barras, monedas (500), salas,
# sonidos de tienda/consumo y consumo de efectos visuales/UI del easter egg
# desde EfectosEasterEgg.

import pygame
import Constantes
from Bizonte import Bizonte
from ComidaArrastrable import ComidaArrastrable
from SistemasPou import SistemasPou
from EasterEgg import EasterEgg

pygame.init()

# Extra de pygame: pygame.mixer inicializa el audio para musica y efectos.
pygame.mixer.init()

pantalla = pygame.display.set_mode((Constantes.ANCHO, Constantes.ALTO))
pygame.display.set_caption("Bizonte Amigo")

fuente_ui = pygame.font.SysFont("arial", 15, bold=True)
fuente_icono = pygame.font.SysFont("arial", 12, bold=True)
fuente_tit = pygame.font.SysFont("arial", 20, bold=True)
fuente_sala = pygame.font.SysFont("arial", 22, bold=True)


# [METODO] Carga un efecto de sonido de forma segura.
def cargar_efecto(ruta):
    try:
        snd = pygame.mixer.Sound(ruta)
        snd.set_volume(0.7)
        return snd
    except (pygame.error, FileNotFoundError):
        return None


# [ARREGLO] Sonidos cargados por seccion.
sonidos = {
    "comer": cargar_efecto(Constantes.RUTAS_SONIDOS["comer"]),
    "bebida": cargar_efecto(Constantes.RUTAS_SONIDOS["bebida"]),
    "pocion": cargar_efecto(Constantes.RUTAS_SONIDOS["pocion"]),
    "jabon": cargar_efecto(Constantes.RUTAS_SONIDOS["jabon"]),
    "regadera": cargar_efecto(Constantes.RUTAS_SONIDOS["regadera"]),
    "abrir_tienda": cargar_efecto(Constantes.RUTAS_SONIDOS["abrir_tienda"]),
    "tienda": cargar_efecto(Constantes.RUTAS_SONIDOS["tienda"]),
    "comprar": cargar_efecto(Constantes.RUTAS_SONIDOS["comprar"]),
    "armario": cargar_efecto(Constantes.RUTAS_SONIDOS["armario"]),
    "almacen": cargar_efecto(Constantes.RUTAS_SONIDOS["almacen"]),
    "lampara": cargar_efecto(Constantes.RUTAS_SONIDOS["lampara"]),
    "easter_desbloqueo": cargar_efecto(Constantes.RUTAS_SONIDOS["easter_desbloqueo"]),
    "easter_10s": cargar_efecto(Constantes.RUTAS_SONIDOS["easter_10s"]),
    "easter_glitch": cargar_efecto(Constantes.RUTAS_SONIDOS["easter_glitch"]),
    "easter_perm_fondo": cargar_efecto(Constantes.RUTAS_SONIDOS["easter_perm_fondo"]),
    "easter_perm_efecto": cargar_efecto(Constantes.RUTAS_SONIDOS["easter_perm_efecto"]),
}


# [METODO] Reproduce el sonido correspondiente si es bebida ("Bebidas") o comida.
def reproducir_sonido_consumo_alimento(item):
    if item is None:
        return

    # [IF / ELSE] Si el articulo pertenece a la categoria Bebidas usa sonido de bebida.
    if item.get("categoria") == "Bebidas":
        if sonidos["bebida"] is not None:
            sonidos["bebida"].play()
    else:
        if sonidos["comer"] is not None:
            sonidos["comer"].play()


# [METODO] Controla el sonido continuo de tienda mientras el panel esta abierto.
def controlar_sonido_tienda(activar):
    snd_t = sonidos["tienda"]
    if snd_t is None:
        return

    if activar:
        if snd_t.get_num_channels() == 0:
            snd_t.play(loops=-1)
    else:
        if snd_t.get_num_channels() > 0:
            snd_t.stop()


# [METODO] Reproduce una pista musical de fondo.
def reproducir_musica(ruta, volumen=0.4):
    try:
        pygame.mixer.music.load(ruta)
        pygame.mixer.music.set_volume(volumen)
        pygame.mixer.music.play(-1)
    except (pygame.error, FileNotFoundError):
        pass


reproducir_musica(Constantes.RUTAS_SONIDOS["musica_fondo"], volumen=0.4)


# [METODO] Carga fondos de salas desde un diccionario de rutas.
def cargar_diccionario_fondos(dic_rutas):
    cargados = {}

    # [CICLO FOR] Recorre cada habitacion y carga su imagen.
    for clave, ruta in dic_rutas.items():
        try:
            img = pygame.image.load(ruta).convert()
            cargados[clave] = pygame.transform.scale(img, (Constantes.ANCHO, Constantes.ALTO))
        except (pygame.error, FileNotFoundError):
            sup = pygame.Surface((Constantes.ANCHO, Constantes.ALTO))
            sup.fill((225, 205, 180))
            cargados[clave] = sup

    return cargados


fondos_normales = cargar_diccionario_fondos(Constantes.IMAGENES_SALAS)
fondos_glitch = cargar_diccionario_fondos(Constantes.IMAGENES_SALAS_GLITCH)

BISONTE_X = Constantes.ANCHO // 2
BISONTE_Y = Constantes.ALTO // 2 + 12
jugador = Bizonte(BISONTE_X, BISONTE_Y, ruta_imagen=Constantes.IMAGEN_BISONTE_NORMAL)

cuadro_arrastre = ComidaArrastrable(
    Constantes.COMIDA_INICIAL_X,
    Constantes.COMIDA_INICIAL_Y,
    Constantes.COMIDA_ANCHO,
    Constantes.COMIDA_ALTO,
)

cuadro_regadera = ComidaArrastrable(165, 580, 100, 100)
cuadro_regadera.establecer_imagen("regadera.png")

cuadro_jabon = ComidaArrastrable(345, 580, 100, 100)
cuadro_jabon.establecer_imagen("JABON.jpeg")

sistemas_pou = SistemasPou(Constantes.ANCHO, Constantes.ALTO)
easter_egg = EasterEgg(Constantes.ANCHO, Constantes.ALTO, Constantes.IMAGEN_EASTER_FONDO)
efectos_ee = easter_egg.efectos

indice_sala = 0
modal_abierto = "ninguno"
categoria_tienda = "Saludables"
comida_seleccionada = None
pocion_seleccionada = None
alpha_luz_dormitorio = 0
ultimo_sonido_bano_ms = 0

# [ARREGLO] Rutas para iconos de las 5 barras.
rutas_iconos_barras = [
    "icono_comida.png",
    "icono_salud.png",
    "icono_diversion.png",
    "icono_energia.png",
    "icono_sanidad.png",
]

# [ARREGLO] Superficies de iconos cargadas.
iconos_cargados = []

# [CICLO FOR] Carga cada icono de forma segura.
for ruta in rutas_iconos_barras:
    try:
        img_icono = pygame.image.load(ruta).convert_alpha()
        img_icono = pygame.transform.scale(img_icono, (24, 24))
        iconos_cargados.append(img_icono)
    except (pygame.error, FileNotFoundError):
        iconos_cargados.append(None)

# [DO WHILE SIMULADO + BREAK] Se ejecuta al menos una vez con while True y break.
paso_inicial = 0
while True:
    paso_inicial += 1

    # [IF] Condicion para romper el ciclo simulado.
    if paso_inicial >= 1:

        # [BREAK] Sale del ciclo.
        break

btn_flecha_izq = pygame.Rect(140, 108, 42, 34)
btn_flecha_der = pygame.Rect(Constantes.ANCHO - 182, 108, 42, 34)

reloj = pygame.time.Clock()

# [COSAS BOOLEANAS] Bandera principal del bucle del juego.
run = True

# [CICLO WHILE] Bucle principal a 60 FPS.
while run:

    reloj.tick(60)
    ahora_ms = pygame.time.get_ticks()
    sala_actual = Constantes.ORDEN_SALAS[indice_sala]

    easter_egg.actualizar_fases(
        ahora_ms,
        jugador,
        Constantes.IMAGEN_BISONTE_GLITCH,
        sonidos["easter_glitch"],
        sonidos["easter_perm_fondo"],
        sonidos["easter_perm_efecto"],
    )

    perm_activo = easter_egg.aspecto_alterado_permanente
    multiplicador_caida = efectos_ee.obtener_multiplicador_caida(perm_activo)

    jugador.fijar_en_centro(BISONTE_X, BISONTE_Y)
    jugador.actualizar_barras(Constantes.CONFIG_BARRAS, multiplicador_caida=multiplicador_caida)

    if easter_egg.pantalla_secreta_activa:
        controlar_sonido_tienda(False)
        easter_egg.dibujar_pantalla_secreta(pantalla, fuente_tit, fuente_ui)
        salir_secreto = easter_egg.manejar_eventos_secreto(
            pygame.event.get(),
            reproducir_musica,
            Constantes.RUTAS_SONIDOS["musica_fondo"],
            jugador.luz_encendida,
            sonidos["easter_desbloqueo"],
            ahora_ms,
        )
        if salir_secreto:
            run = False
        pygame.display.update()
        continue

    controlar_sonido_tienda(modal_abierto == "tienda" and jugador.luz_encendida)

    ox = easter_egg.shake_x
    oy = easter_egg.shake_y
    ux = ox + efectos_ee.temblor_ui_x
    uy = oy + efectos_ee.temblor_ui_y

    # [IF / ELSE] Usa fondos alterados permanentemente si ya termino la secuencia o fondos normales.
    dic_fondos_activo = fondos_glitch if perm_activo else fondos_normales
    if sala_actual == "dormitorio":
        clave_fondo = (
            "dormitorio_encendido" if jugador.luz_encendida else "dormitorio_apagado"
        )
    else:
        clave_fondo = sala_actual

    pantalla.blit(dic_fondos_activo.get(clave_fondo, dic_fondos_activo["cocina"]), (ox, oy))

    # [SWITCH / MATCH-CASE] Luz leve en laboratorio y animacion de apagado en dormitorio.
    match sala_actual:
        case "laboratorio":
            luz_lab = pygame.Surface((Constantes.ANCHO, Constantes.ALTO), pygame.SRCALPHA)
            luz_lab.fill((70, 180, 160, 45))
            pantalla.blit(luz_lab, (ox, oy))

        case "dormitorio":
            if not jugador.luz_encendida:
                if alpha_luz_dormitorio < 155:
                    alpha_luz_dormitorio += 8
                    if alpha_luz_dormitorio > 155:
                        alpha_luz_dormitorio = 155
            else:
                if alpha_luz_dormitorio > 0:
                    alpha_luz_dormitorio -= 10
                    if alpha_luz_dormitorio < 0:
                        alpha_luz_dormitorio = 0

            if alpha_luz_dormitorio > 0:
                oscuridad = pygame.Surface((Constantes.ANCHO, Constantes.ALTO), pygame.SRCALPHA)
                oscuridad.fill((15, 20, 45, alpha_luz_dormitorio))
                pantalla.blit(oscuridad, (ox, oy))

        case _:
            pass

    # El bisonte no aplica el temblor permanente de UI/objetos.
    jugador.forma.x += ox
    jugador.forma.y += oy
    jugador.dibujar(pantalla)
    jugador.forma.x -= ox
    jugador.forma.y -= oy

    # --- MONEDAS ARRIBA A LA IZQUIERDA ---
    moneda_rect = pygame.Rect(14 + ux, 20 + uy, 34, 34)
    pygame.draw.ellipse(
        pantalla, efectos_ee.color_demoniaco_o_normal(Constantes.DORADO, perm_activo), moneda_rect
    )
    pygame.draw.ellipse(pantalla, Constantes.NEGRO, moneda_rect, width=2)
    txt_mon = fuente_sala.render(str(jugador.monedas), True, Constantes.BLANCO)
    txt_mon_sombra = fuente_sala.render(str(jugador.monedas), True, Constantes.NEGRO)
    pantalla.blit(txt_mon_sombra, (54 + ux, 25 + uy))
    pantalla.blit(txt_mon, (52 + ux, 23 + uy))

    # --- 5 BARRAS VERTICALES ESTILO POU ---
    ancho_barra = 60
    alto_barra = 68
    separacion = 10
    total_barras = len(Constantes.CONFIG_BARRAS)
    inicio_x = 122
    inicio_y = 20

    # [CICLO FOR] Dibuja cada barra vertical y su zona de icono.
    for i in range(total_barras):
        clave, etiqueta, color_relleno, _vel = Constantes.CONFIG_BARRAS[i]
        bx = inicio_x + i * (ancho_barra + separacion) + ux
        by = inicio_y + uy

        rect_barra = pygame.Rect(bx, by, ancho_barra, alto_barra)
        pygame.draw.rect(pantalla, Constantes.GRIS_FONDO_BARRA, rect_barra, border_radius=8)

        porcentaje = jugador.valores[clave] / 100.0
        alto_relleno = int(porcentaje * alto_barra)
        relleno_y = by + (alto_barra - alto_relleno)

        # [IF] Dibuja el relleno desde abajo si hay valor mayor a cero.
        if alto_relleno > 0:
            rect_relleno = pygame.Rect(bx, relleno_y, ancho_barra, alto_relleno)
            color_bar_final = efectos_ee.color_demoniaco_o_normal(color_relleno, perm_activo)
            pygame.draw.rect(pantalla, color_bar_final, rect_relleno, border_radius=8)

        efectos_ee.aplicar_tinte_demoniaco(pantalla, rect_barra, perm_activo, alfa=55)
        pygame.draw.rect(pantalla, Constantes.NEGRO, rect_barra, width=2, border_radius=8)

        zona_icono = pygame.Rect(0, 0, 30, 30)
        zona_icono.center = rect_barra.center
        pygame.draw.rect(pantalla, Constantes.GRIS_ZONA_ICONO, zona_icono, border_radius=6)
        efectos_ee.aplicar_tinte_demoniaco(pantalla, zona_icono, perm_activo, alfa=65)
        pygame.draw.rect(pantalla, Constantes.NEGRO, zona_icono, width=2, border_radius=6)

        # [IF / ELSE] Muestra imagen del icono o etiqueta temporal.
        if i < len(iconos_cargados) and iconos_cargados[i] is not None:
            pantalla.blit(
                iconos_cargados[i],
                iconos_cargados[i].get_rect(center=zona_icono.center),
            )
        else:
            txt_ico = fuente_icono.render(etiqueta, True, Constantes.NEGRO)
            pantalla.blit(txt_ico, txt_ico.get_rect(center=zona_icono.center))

    # --- FLECHAS < Y > PARA CAMBIAR DE SALA ---
    flecha_izq_dib = btn_flecha_izq.move(ux, uy)
    flecha_der_dib = btn_flecha_der.move(ux, uy)
    pygame.draw.rect(
        pantalla, efectos_ee.color_demoniaco_o_normal(Constantes.BLANCO, perm_activo), flecha_izq_dib, border_radius=6
    )
    pygame.draw.rect(pantalla, Constantes.NEGRO, flecha_izq_dib, width=2, border_radius=6)
    pantalla.blit(fuente_sala.render("<", True, Constantes.NEGRO), (flecha_izq_dib.x + 13, flecha_izq_dib.y + 3))

    pygame.draw.rect(
        pantalla, efectos_ee.color_demoniaco_o_normal(Constantes.BLANCO, perm_activo), flecha_der_dib, border_radius=6
    )
    pygame.draw.rect(pantalla, Constantes.NEGRO, flecha_der_dib, width=2, border_radius=6)
    pantalla.blit(fuente_sala.render(">", True, Constantes.NEGRO), (flecha_der_dib.x + 13, flecha_der_dib.y + 3))

    txt_sala = fuente_tit.render(sala_actual.replace("_", " ").upper(), True, Constantes.BLANCO)
    pantalla.blit(txt_sala, txt_sala.get_rect(center=(Constantes.ANCHO // 2 + ux, 125 + uy)))

    # --- RECORRIDO DE MATRIZ ---
    # [CICLO FOR] Ciclos anidados para recorrer la matriz.
    celdas_matriz = 0
    for fila in range(len(Constantes.MATRIZ_GRID_DECO)):
        for col in range(len(Constantes.MATRIZ_GRID_DECO[fila])):

            # [IF] Suma celdas activas en la matriz.
            if Constantes.MATRIZ_GRID_DECO[fila][col] == 1:
                celdas_matriz += 1

    # --- OPCIONES DE LA SALA ACTUAL ---
    btn_almacen = pygame.Rect(45, 595, 115, 65)
    btn_tienda = pygame.Rect(Constantes.ANCHO - 160, 595, 115, 65)
    btn_extra_1 = pygame.Rect(Constantes.ANCHO // 2 - 70, 695, 140, 42)

    btn_almacen_dib = btn_almacen.move(ux, uy)
    btn_tienda_dib = btn_tienda.move(ux, uy)
    btn_extra_1_dib = btn_extra_1.move(ux, uy)

    usa_arrastre_simple = False
    nombre_item_arrastre = ""
    cantidad_item_arrastre = None
    item_activo_para_consumir = None
    ruta_imagen_arrastre = ""

    # [SWITCH / MATCH-CASE] Configura botones y cuadro arrastrable por sala.
    match sala_actual:
        case "cocina":
            usa_arrastre_simple = True
            cuadro_arrastre.bloqueado_reagarre = False
            if comida_seleccionada is not None:
                nombre_item_arrastre = comida_seleccionada["nombre"]
                cantidad_item_arrastre = jugador.inventario_comida.get(comida_seleccionada["id"], 0)
                item_activo_para_consumir = comida_seleccionada
                ruta_imagen_arrastre = comida_seleccionada.get("imagen", "")

            pygame.draw.rect(
                pantalla, efectos_ee.color_demoniaco_o_normal((120, 190, 110), perm_activo), btn_almacen_dib, border_radius=10
            )
            pygame.draw.rect(pantalla, Constantes.NEGRO, btn_almacen_dib, width=2, border_radius=10)
            pantalla.blit(fuente_ui.render("Almacen", True, Constantes.NEGRO), (btn_almacen_dib.x + 25, btn_almacen_dib.y + 22))

            pygame.draw.rect(
                pantalla, efectos_ee.color_demoniaco_o_normal((235, 140, 65), perm_activo), btn_tienda_dib, border_radius=10
            )
            pygame.draw.rect(pantalla, Constantes.NEGRO, btn_tienda_dib, width=2, border_radius=10)
            pantalla.blit(fuente_ui.render("Tienda", True, Constantes.NEGRO), (btn_tienda_dib.x + 32, btn_tienda_dib.y + 22))

        case "laboratorio":
            usa_arrastre_simple = True
            if pocion_seleccionada is not None:
                es_poc_oculta = pocion_seleccionada.get("oculta", False)
                cuadro_arrastre.bloqueado_reagarre = es_poc_oculta and easter_egg.usado_una_vez
                nombre_item_arrastre = pocion_seleccionada["nombre"]
                cantidad_item_arrastre = jugador.inventario_pociones.get(pocion_seleccionada["id"], 0)
                item_activo_para_consumir = pocion_seleccionada
                ruta_imagen_arrastre = pocion_seleccionada.get("imagen", "")
            else:
                cuadro_arrastre.bloqueado_reagarre = False

            pygame.draw.rect(
                pantalla, efectos_ee.color_demoniaco_o_normal((110, 180, 210), perm_activo), btn_almacen_dib, border_radius=10
            )
            pygame.draw.rect(pantalla, Constantes.NEGRO, btn_almacen_dib, width=2, border_radius=10)
            pantalla.blit(fuente_ui.render("Almacen", True, Constantes.NEGRO), (btn_almacen_dib.x + 25, btn_almacen_dib.y + 22))

            pygame.draw.rect(
                pantalla, efectos_ee.color_demoniaco_o_normal((235, 140, 65), perm_activo), btn_tienda_dib, border_radius=10
            )
            pygame.draw.rect(pantalla, Constantes.NEGRO, btn_tienda_dib, width=2, border_radius=10)
            pantalla.blit(fuente_ui.render("Tienda", True, Constantes.NEGRO), (btn_tienda_dib.x + 32, btn_tienda_dib.y + 22))

        case "sala":
            cuadro_arrastre.bloqueado_reagarre = False
            btn_juegos = pygame.Rect(Constantes.ANCHO // 2 - 90 + ux, 600 + uy, 180, 60)
            pygame.draw.rect(
                pantalla, efectos_ee.color_demoniaco_o_normal((145, 95, 235), perm_activo), btn_juegos, border_radius=10
            )
            pygame.draw.rect(pantalla, Constantes.NEGRO, btn_juegos, width=2, border_radius=10)
            txt_j = fuente_tit.render("Juegos", True, Constantes.BLANCO)
            pantalla.blit(txt_j, txt_j.get_rect(center=btn_juegos.center))

        case "bano":
            cuadro_arrastre.bloqueado_reagarre = False
            cuadro_regadera.rect.move_ip(ux, uy)
            cuadro_regadera.dibujar(pantalla, fuente_ui, nombre_item="Regadera", es_herramienta=True)
            efectos_ee.aplicar_tinte_demoniaco(pantalla, cuadro_regadera.rect, perm_activo, alfa=75)
            cuadro_regadera.rect.move_ip(-ux, -uy)

            cuadro_jabon.rect.move_ip(ux, uy)
            cuadro_jabon.dibujar(pantalla, fuente_ui, nombre_item="Jabon", es_herramienta=True)
            efectos_ee.aplicar_tinte_demoniaco(pantalla, cuadro_jabon.rect, perm_activo, alfa=75)
            cuadro_jabon.rect.move_ip(-ux, -uy)

        case "dormitorio":
            cuadro_arrastre.bloqueado_reagarre = False
            pygame.draw.rect(
                pantalla, efectos_ee.color_demoniaco_o_normal((150, 130, 210), perm_activo), btn_almacen_dib, border_radius=10
            )
            pygame.draw.rect(pantalla, Constantes.NEGRO, btn_almacen_dib, width=2, border_radius=10)
            pantalla.blit(fuente_ui.render("Armario", True, Constantes.NEGRO), (btn_almacen_dib.x + 28, btn_almacen_dib.y + 22))

            pygame.draw.rect(
                pantalla, efectos_ee.color_demoniaco_o_normal((235, 140, 65), perm_activo), btn_tienda_dib, border_radius=10
            )
            pygame.draw.rect(pantalla, Constantes.NEGRO, btn_tienda_dib, width=2, border_radius=10)
            pantalla.blit(fuente_ui.render("Tienda", True, Constantes.NEGRO), (btn_tienda_dib.x + 32, btn_tienda_dib.y + 22))

            estado_luz_txt = "Apagar Luz" if jugador.luz_encendida else "Prender Luz"
            pygame.draw.rect(
                pantalla, efectos_ee.color_demoniaco_o_normal((250, 225, 110), perm_activo), btn_extra_1_dib, border_radius=8
            )
            pygame.draw.rect(pantalla, Constantes.NEGRO, btn_extra_1_dib, width=2, border_radius=8)
            pantalla.blit(fuente_ui.render(estado_luz_txt, True, Constantes.NEGRO), (btn_extra_1_dib.x + 25, btn_extra_1_dib.y + 12))

        case _:
            pass

    if usa_arrastre_simple:
        cuadro_arrastre.establecer_imagen(ruta_imagen_arrastre)
        cuadro_arrastre.rect.move_ip(ux, uy)
        cuadro_arrastre.dibujar(
            pantalla,
            fuente_ui,
            nombre_item=nombre_item_arrastre,
            cantidad=cantidad_item_arrastre,
            es_herramienta=False,
        )
        if sala_actual == "laboratorio":
            efectos_ee.aplicar_tinte_demoniaco(pantalla, cuadro_arrastre.rect, perm_activo, alfa=75)
        cuadro_arrastre.rect.move_ip(-ux, -uy)

    botones_cat = []
    botones_compra = []
    botones_sel = []
    boton_abrir_secreto = None

    if modal_abierto == "tienda":
        botones_cat, botones_compra, boton_abrir_secreto = sistemas_pou.dibujar_tienda(
            pantalla,
            sala_actual,
            categoria_tienda,
            easter_egg.pocion_oculta_desbloqueada,
            easter_egg.pocion_oculta_comprada,
            fuente_tit,
            fuente_ui,
        )
    elif modal_abierto == "almacen":
        botones_sel = sistemas_pou.dibujar_almacen(
            pantalla,
            sala_actual,
            jugador,
            easter_egg.pocion_oculta_desbloqueada,
            fuente_tit,
            fuente_ui,
        )
    elif modal_abierto == "armario":
        sistemas_pou.dibujar_armario(pantalla, fuente_tit, fuente_ui)

    easter_egg.dibujar_efectos_pantalla(pantalla, ahora_ms)
    easter_egg.dibujar_mensaje_desbloqueo(pantalla, fuente_ui, ahora_ms)

    # --- EVENTOS ---
    # [CICLO FOR] Procesa eventos de ventana y mouse.
    for event in pygame.event.get():
        accion_evento = "NINGUNA"

        if event.type == pygame.QUIT:
            accion_evento = "SALIR"
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            pos = event.pos

            # [IF / ELSE] Si hay panel abierto, atiende primero sus botones.
            if modal_abierto != "ninguno":
                if sistemas_pou.boton_cerrar.collidepoint(pos):
                    modal_abierto = "ninguno"
                elif boton_abrir_secreto is not None and boton_abrir_secreto.collidepoint(pos):
                    modal_abierto = "ninguno"
                    easter_egg.abrir_pantalla_secreta(
                        reproducir_musica, Constantes.RUTAS_SONIDOS["easter_musica"]
                    )
                else:
                    # [CICLO FOR] Cambia categoria en tienda.
                    for rect_c, cat_nombre in botones_cat:
                        if rect_c.collidepoint(pos):
                            categoria_tienda = cat_nombre

                    # [CICLO FOR] Compra articulos de la tienda (pocion oculta solo 1 vez).
                    for rect_b, item_obj, dest in botones_compra:
                        if rect_b.collidepoint(pos):
                            es_oculta = item_obj.get("oculta", False)
                            if not (es_oculta and easter_egg.pocion_oculta_comprada):
                                if jugador.comprar_item(item_obj, destino=dest):
                                    if jugador.luz_encendida and sonidos["comprar"] is not None:
                                        sonidos["comprar"].play()
                                    if es_oculta:
                                        easter_egg.pocion_oculta_comprada = True

                    # [CICLO FOR] Elige alimento o pocion desde almacen.
                    for rect_s, item_sel in botones_sel:
                        if rect_s.collidepoint(pos):
                            if sala_actual == "laboratorio":
                                pocion_seleccionada = item_sel
                            else:
                                comida_seleccionada = item_sel
                            modal_abierto = "ninguno"
            else:
                if btn_flecha_izq.collidepoint(pos):
                    indice_sala = (indice_sala - 1) % len(Constantes.ORDEN_SALAS)
                    modal_abierto = "ninguno"
                    cuadro_arrastre.volver_al_origen()
                    cuadro_regadera.volver_al_origen()
                    cuadro_jabon.volver_al_origen()
                elif btn_flecha_der.collidepoint(pos):
                    indice_sala = (indice_sala + 1) % len(Constantes.ORDEN_SALAS)
                    modal_abierto = "ninguno"
                    cuadro_arrastre.volver_al_origen()
                    cuadro_regadera.volver_al_origen()
                    cuadro_jabon.volver_al_origen()
                elif sala_actual in ("cocina", "laboratorio", "dormitorio") and btn_tienda.collidepoint(pos):
                    modal_abierto = "tienda"
                    if jugador.luz_encendida and sonidos["abrir_tienda"] is not None:
                        sonidos["abrir_tienda"].play()
                elif sala_actual in ("cocina", "laboratorio") and btn_almacen.collidepoint(pos):
                    modal_abierto = "almacen"
                    if jugador.luz_encendida and sonidos["almacen"] is not None:
                        sonidos["almacen"].play()
                elif sala_actual == "dormitorio" and btn_almacen.collidepoint(pos):
                    modal_abierto = "armario"
                    if jugador.luz_encendida and sonidos["armario"] is not None:
                        sonidos["armario"].play()
                elif sala_actual == "dormitorio" and btn_extra_1.collidepoint(pos):
                    jugador.luz_encendida = not jugador.luz_encendida
                    if sonidos["lampara"] is not None:
                        sonidos["lampara"].play()
                    if not jugador.luz_encendida:
                        controlar_sonido_tienda(False)
                        pygame.mixer.music.stop()
                        pygame.mixer.pause()
                    else:
                        pygame.mixer.unpause()
                        if not easter_egg.evento_iniciado:
                            reproducir_musica(Constantes.RUTAS_SONIDOS["musica_fondo"], volumen=0.4)
                elif sala_actual == "bano":
                    if cuadro_regadera.iniciar_arrastre(pos, disponible=True):
                        accion_evento = "INICIO_ARRASTRE"
                    elif cuadro_jabon.iniciar_arrastre(pos, disponible=True):
                        accion_evento = "INICIO_ARRASTRE"
                elif usa_arrastre_simple:
                    disp = (
                        item_activo_para_consumir is not None
                        and (cantidad_item_arrastre is not None and cantidad_item_arrastre > 0)
                    )
                    if cuadro_arrastre.iniciar_arrastre(pos, disponible=disp):
                        accion_evento = "INICIO_ARRASTRE"

        elif event.type == pygame.MOUSEMOTION:
            if sala_actual == "bano":
                if cuadro_regadera.arrastrando:
                    cuadro_regadera.actualizar_arrastre(event.pos)
                    accion_evento = "ARRASTRANDO"
                elif cuadro_jabon.arrastrando:
                    cuadro_jabon.actualizar_arrastre(event.pos)
                    accion_evento = "ARRASTRANDO"
            elif cuadro_arrastre.arrastrando:
                cuadro_arrastre.actualizar_arrastre(event.pos)
                accion_evento = "ARRASTRANDO"

        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if cuadro_regadera.arrastrando or cuadro_jabon.arrastrando or cuadro_arrastre.arrastrando:
                accion_evento = "SOLTAR_ITEM"

        # [SWITCH / MATCH-CASE] Ejecuta accion segun el evento detectado.
        match accion_evento:
            case "SALIR":
                run = False

                # [BREAK] Sale del ciclo de eventos al cerrar.
                break

            case "INICIO_ARRASTRE":
                pass

            case "ARRASTRANDO":
                if sala_actual == "bano":
                    if cuadro_regadera.arrastrando and cuadro_regadera.esta_cerca_del_bisonte(jugador.forma, distancia_max=45):
                        jugador.limpiar_con_herramienta(incremento=0.5)
                        if jugador.luz_encendida and ahora_ms - ultimo_sonido_bano_ms >= 350 and sonidos["regadera"] is not None:
                            sonidos["regadera"].play()
                            ultimo_sonido_bano_ms = ahora_ms
                    elif cuadro_jabon.arrastrando and cuadro_jabon.esta_cerca_del_bisonte(jugador.forma, distancia_max=45):
                        jugador.limpiar_con_herramienta(incremento=0.5)
                        if jugador.luz_encendida and ahora_ms - ultimo_sonido_bano_ms >= 350 and sonidos["jabon"] is not None:
                            sonidos["jabon"].play()
                            ultimo_sonido_bano_ms = ahora_ms
                elif cuadro_arrastre.esta_cerca_del_bisonte(jugador.forma, distancia_max=34):
                    if sala_actual == "cocina" and item_activo_para_consumir is not None:
                        if jugador.consumir_comida(item_activo_para_consumir):
                            if jugador.luz_encendida:
                                reproducir_sonido_consumo_alimento(item_activo_para_consumir)
                        cuadro_arrastre.volver_al_origen()
                    elif sala_actual == "laboratorio" and item_activo_para_consumir is not None:
                        if item_activo_para_consumir.get("oculta", False):
                            easter_egg.intentar_activar_secuencia(
                                cuadro_arrastre, sonidos["easter_10s"], ahora_ms
                            )
                        else:
                            if jugador.consumir_pocion(item_activo_para_consumir):
                                if jugador.luz_encendida and sonidos["pocion"] is not None:
                                    sonidos["pocion"].play()
                        cuadro_arrastre.volver_al_origen()

            case "SOLTAR_ITEM":
                if sala_actual != "bano":
                    if cuadro_arrastre.esta_cerca_del_bisonte(jugador.forma, distancia_max=34):
                        if sala_actual == "cocina" and item_activo_para_consumir is not None:
                            if jugador.consumir_comida(item_activo_para_consumir):
                                if jugador.luz_encendida:
                                    reproducir_sonido_consumo_alimento(item_activo_para_consumir)
                        elif sala_actual == "laboratorio" and item_activo_para_consumir is not None:
                            if item_activo_para_consumir.get("oculta", False):
                                easter_egg.intentar_activar_secuencia(
                                    cuadro_arrastre, sonidos["easter_10s"], ahora_ms
                                )
                            else:
                                if jugador.consumir_pocion(item_activo_para_consumir):
                                    if jugador.luz_encendida and sonidos["pocion"] is not None:
                                        sonidos["pocion"].play()

                cuadro_arrastre.volver_al_origen()
                cuadro_regadera.volver_al_origen()
                cuadro_jabon.volver_al_origen()

            case _:
                pass

    pygame.display.update()

pygame.quit()