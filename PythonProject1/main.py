import pygame
import sys

pygame.init()

# Ventana
ANCHO, ALTO = 900, 500
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Contra - Python")

reloj = pygame.time.Clock()
FPS = 60

# Cargar imágenes
idle = pygame.image.load("assets/player/idle.png").convert_alpha()
run1 = pygame.image.load("assets/player/run1.png").convert_alpha()
run2 = pygame.image.load("assets/player/run2.png").convert_alpha()
jump_img = pygame.image.load("assets/player/jump.png").convert_alpha()

# Escalar sprites
idle = pygame.transform.scale(idle, (50, 70))
run1 = pygame.transform.scale(run1, (50, 70))
run2 = pygame.transform.scale(run2, (50, 70))
jump_img = pygame.transform.scale(jump_img, (50, 70))

animacion_correr = [run1, run2]
frame = 0
contador_animacion = 0

# Jugador
x = 100
y = 360
vel = 5
vel_y = 0
salto = False
gravedad = 1

# Fondo
fondo = pygame.image.load("assets/background/level1.png").convert()
fondo = pygame.transform.scale(fondo, (1800, 500))
scroll = 0

while True:
    reloj.tick(FPS)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    teclas = pygame.key.get_pressed()
    moviendo = False

    if teclas[pygame.K_d]:
        x += vel
        scroll -= vel
        moviendo = True
    if teclas[pygame.K_a]:
        x -= vel
        scroll += vel
        moviendo = True

    # Salto
    if teclas[pygame.K_w] and not salto:
        salto = True
        vel_y = -18

    if salto:
        y += vel_y
        vel_y += gravedad
        if y >= 360:
            y = 360
            salto = False

    # Fondo
    pantalla.blit(fondo, (scroll, 0))

    # Animación
    if salto:
        pantalla.blit(jump_img, (x, y))
    elif moviendo:
        contador_animacion += 1
        if contador_animacion >= 10:
            frame = (frame + 1) % len(animacion_correr)
            contador_animacion = 0
        pantalla.blit(animacion_correr[frame], (x, y))
    else:
        pantalla.blit(idle, (x, y))

    pygame.display.update()


