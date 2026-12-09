import pygame
from Widgets import GUI_ids

class Label:
    def __init__(self, text, font, size, color, bg, antialias, pos: tuple[int, int], screen):
        global GUI_ids
        self.id = str(len(GUI_ids))
        GUI_ids[self.id] = (self, None)
        self.text = text
        self.font = font
        self.screen: pygame.surface.Surface = screen
        self.size = size
        self.bg = bg
        self.color = color
        self.antialias = antialias
        self.pos = [pos[0], pos[1]]
        self.sur = self._cached_surface(self._render, force=True)

    def display(self):
        self.screen.blit(self.sur, [*self.pos])

    def _destroy(self):
        global GUI_ids
        del GUI_ids[self.id]

    def is_clicked(self): return (False, (False, False, False))

    def _mouse_clicked(self, *args): return

    def _mouse_wheeled(self, *args): return

    def set_size(self, size): self.size = size; self.rebuild()

    def set_text(self, string): self.text = string; self.rebuild()

    def set_font(self, font): self.font = font; self.rebuild()

    def set_bg(self, bg): self.bg = bg; self.rebuild()

    def set_color(self, color): self.color = color; self.rebuild()

    def set_antialias(self, antialias): self.antialias = antialias; self.rebuild()

    def self_pos(self, pos): self.pos = pos; self.rebuild()

    def __set_surface(self, surface, you_know_what_are_you_doing):
        """
        You need to make sure you know what you are doing.
        :param surface: src Surface
        :param you_know_what_are_you_doing: You need to make this param True to ensure you know what you are doing.
        :return: None
        """
        if you_know_what_are_you_doing:
            self.sur = surface

    def _cache_check(self):
        key = self._cache_key()
        if getattr(self, "_cache_surf", None) is not None and key == self._cache_key_value:
            return True, self._cache_surf
        return False, key

    def _cache_store(self, key, surface):
        self._cache_key_value = key
        self._cache_surf = surface
        return surface

    def _cached_surface(self, draw, force=False):
        hit, key = self._cache_check()
        if force:
            return self._cache_store(self._cache_key(), draw())
        if hit:
            return key
        return self._cache_store(key, draw())

    def _cache_key(self):
        return (self.text, self.font, self.size, self.color, self.bg, self.antialias)

    def _render(self):
        return pygame.sysfont.SysFont(self.font, self.size).render(self.text, self.antialias, self.color, self.bg)

    def rebuild(self):
        self.sur = self._cached_surface(self._render, force=True)
