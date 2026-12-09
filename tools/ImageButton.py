import pygame
from Widgets import Widgets, GUI_ids

class ImageButton(Widgets):
    def __init__(self, mouse, image, x, y, clicked_program, scale=1.0, alpha=255, bg=None, onDestroy=None):
        global GUI_ids
        self.id = str(len(GUI_ids))
        GUI_ids[self.id] = (self, clicked_program)
        self.program = clicked_program
        self.mouse = mouse
        self.x = x
        self.y = y
        self.scale = scale
        self.alpha = alpha
        self.bg = bg
        w = int(image.get_width() * scale)
        h = int(image.get_height() * scale)
        self.rect = pygame.Rect(x, y, w, h)
        self.orig_image = image
        self.onDestroy = onDestroy
        super().__init__(mouse, self.rect, onDestroy)

    def run_program(self, *args):
        args = args[0]
        self.program(args)

    def _mouse_clicked(self, *args):
        args = list(args)
        args.append(self)
        self.program(args)

    def _mouse_wheeled(self, **kwargs):
        pass

    def _cache_key(self):
        return super()._cache_key() + (id(self.orig_image), self.rect.w, self.rect.h, self.bg, self.alpha)

    def _render(self, key):
        temp = pygame.transform.smoothscale(self.orig_image, (self.rect.w, self.rect.h))
        if self.bg is not None:
            bg_surf = pygame.Surface((self.rect.w, self.rect.h))
            bg_surf.fill(self.bg)
            bg_surf.blit(temp, (0, 0))
            temp = bg_surf
        if self.alpha != 255:
            temp.set_alpha(self.alpha)
        return temp

    def display(self, screen):
        hit, key = self._cache_check()
        if hit:
            temp = key
        else:
            temp = self._cache_store(key, self._render(key))
        screen.blit(temp, (self.x, self.y))

    def _destroy(self):
        GUI_ids.__delitem__(self.id)
        if self.onDestroy is not None:
            self.onDestroy()
