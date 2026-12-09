from typing import Callable, Any, Literal
import pygame
# GUI_ids: {"ID": (self, handler)}
GUI_ids: dict[str, tuple[Any, Callable | None]] = {}

class Widgets:
    def __init__(self, mouse = None, rect: pygame.Rect | None = None, onDestroy: None | Callable = None):
        self.mouse = mouse
        self.rect = rect
        self.onDestroy = onDestroy

    def is_clicked(self) -> tuple[Literal[True], tuple[bool, bool, bool]] | tuple[
        Literal[False], tuple[bool, bool, bool]] | tuple[
                                Literal[False], tuple[Literal[False], Literal[False], Literal[False]]]:
        press = pygame.mouse.get_pressed()
        if press[0] or press[1] or press[2]:
            if self.rect.colliderect(self.mouse.get_mouse_rect()):
                return True, press
            else:
                return False, press
        return False, (False, False, False)

    def _cache_key(self):
        return (
            self.rect.x,
            self.rect.y,
            getattr(self, "pressed", False),
            getattr(self, "hover", False),
            getattr(self, "enabled", True),
        )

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
