from tools import pygame_GUI as GUI
import pygame
from pygame.colordict import THECOLORS as colors
pygame.init()

running = True
screen = pygame.display.set_mode([640, 480], pygame.RESIZABLE)
clock = pygame.time.Clock()
mouse = GUI.Mouse()

while running:
    for ev in pygame.event.get():
        if ev.type == pygame.QUIT:
            running = False
            break

    screen.fill(colors['white'])
    mouse.update()
    pygame.display.flip()
    clock.tick_busy_loop(30)
