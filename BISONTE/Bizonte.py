import pygame
import math

class Bizonte:
    def __init__(self, x, y):
        self.forma = pygame.Rect(0, 0, 80, 80)
        self.forma.center = (x, y)

        self.pos_x = float(x)
        self.pos_y = float(y)

        self.destino_x = x
        self.destino_y = y

        self.velocidad = 5
        self.salud = 100

    def dibujar(self, ventana):
        pygame.draw.rect(ventana, (255, 255, 0), self.forma)

    def actualizar(self):
        distancia_x = self.destino_x - self.pos_x
        distancia_y = self.destino_y - self.pos_y
        distancia_total = math.hypot(distancia_x, distancia_y)

        if distancia_total > self.velocidad:
            self.pos_x += (distancia_x / distancia_total) * self.velocidad
            self.pos_y += (distancia_y / distancia_total) * self.velocidad

        self.forma.centerx = int(self.pos_x)
        self.forma.centery = int(self.pos_y)

        self.salud -= 0.05

        if self.salud < 0:
            self.salud = 0
        if self.salud > 100:
            self.salud = 100

    def comer(self):
        self.salud += 20
        print("El bisonte comió y recuperó vida!")