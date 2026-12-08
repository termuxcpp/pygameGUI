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
