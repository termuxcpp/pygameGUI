import pygame

class Mouse:
    def __init__(self):
        self.mouse_rect = pygame.Rect(0, 0, 1, 1)

    def update(self):
        self.mouse_rect.topleft = pygame.mouse.get_pos()

    def get_mouse_rect(self):
        return self.mouse_rect
