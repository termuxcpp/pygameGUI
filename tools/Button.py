import pygame
from Widgets import Widgets, GUI_ids

class Button(Widgets):
    def __init__(self, mouse, x, y, width, height, bg, font: pygame.Surface, clicked_program=None, onDestroy=None):
        global GUI_ids
        self.id = str(len(GUI_ids))
        GUI_ids[self.id] = (self, clicked_program)
        rect = pygame.Rect(x, y, width, height)
        super().__init__(mouse, rect, onDestroy)
        self.program = clicked_program
        self.background = bg
        self.font = font

    def run_program(self, pressed: tuple[bool, bool, bool, bool, bool, float, float, float, float]):
        if self.program:
            self.program(pressed)

    def _mouse_wheeled(self, *args):
        pass

    def _mouse_clicked(self, *args):
        if self.program is not None:
            args = list(args)
            args.append(self)
            self.program(args)

    def _cache_key(self):
        return super()._cache_key() + (self.background, id(self.font), self.rect.width, self.rect.height)

    def _render(self):
        surface = pygame.Surface((self.rect.width, self.rect.height))
        surface.fill(self.background)
        if self.font:
            text_rect = self.font.get_rect(center=(self.rect.width // 2, self.rect.height // 2))
            surface.blit(self.font, text_rect)
        return surface

    def display(self, screen: pygame.Surface):
        screen.blit(self._cached_surface(self._render), self.rect.topleft)

    def _destroy(self):
        GUI_ids.__delitem__(self.id)
