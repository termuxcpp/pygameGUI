from typing import Callable
import pygame
from Widgets import Widgets, GUI_ids
from Mouse import Mouse

class Image(Widgets):
    def __init__(self, mouse: Mouse, surface: pygame.surface.Surface, x, y, scale: float = 1.0,
                 onDestroy: Callable | None = None):
        global GUI_ids
        self.id = str(len(GUI_ids))
        GUI_ids[self.id] = (self, None)
        self.mouse = mouse
        self.rect = None
        self.surface = surface
        self.scale = scale
        self.x = x
        self.y = y
        self.scaled_surface = pygame.transform.scale_by(surface, scale)
        self.rect = self.scaled_surface.get_rect(left=self.x, top=self.y)
        self.x = self.rect.left
        self.y = self.rect.top
        super().__init__(mouse, self.rect, onDestroy)

    def _cache_key(self):
        return super()._cache_key() + (id(self.surface), self.scale, self.rect.width, self.rect.height)

    def display(self, screen: pygame.surface.Surface):
        screen.blit(self._cached_surface(self._render), (self.x, self.y))

    def _render(self):
        return pygame.transform.scale_by(self.surface, self.scale)

    def set_scale(self, scale: int | float = 1.0):
        self.scale = scale
        self.scaled_surface = self._cached_surface(self._render, force=True)
        self.rect = self.scaled_surface.get_rect(left=self.x, top=self.y)
        self.x = self.rect.left
        self.y = self.rect.top

    def _destroy(self):
        GUI_ids.__delitem__(self.id)
        if self.onDestroy is not None:
            self.onDestroy()
