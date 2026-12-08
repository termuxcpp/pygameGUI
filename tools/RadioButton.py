from typing import Callable, Any
import pygame
from Widgets import Widgets, GUI_ids
from Mouse import Mouse

class RadioButton(Widgets):
    def __init__(self, mouse: Mouse, pos_size: tuple[float, float, int, int], scale: float = 1.0
                 , color: tuple[int, int, int] = (0, 0, 0),
                 onDestroy: None | Callable = None, radioGroup: Any = None):
        global GUI_ids
        self.id = str(len(GUI_ids))
        GUI_ids[self.id] = (self, None)
        self.mouse = mouse
        self.pos = [pos_size[0], pos_size[1]]
        self.size = [pos_size[2], pos_size[3]]
        self.onDestroy = onDestroy
        self.triggered = False
        self.color = color
        self.radioGroup = radioGroup
        self.scale = scale
        self.rect = pygame.rect.Rect(self.pos[0], self.pos[1], self.size[0], self.size[1])
        super().__init__(mouse=self.mouse, rect=self.rect, onDestroy=self.onDestroy)

    def _mouse_wheeled(self, *args):
        pass

    def _mouse_clicked(self, *args):
        self.triggered = not self.triggered
        if self.radioGroup is not None:
            self.radioGroup.state_changed(self, self.triggered)

        if self.radioGroup is not None:
            if self.radioGroup._RadioGroup__all_not_choice():
                self.triggered = True

    def get_state(self):
        return self.triggered

    def _destroy(self):
        global GUI_ids
        del GUI_ids[self.id]

    def set_state(self, state: bool, radioGroup_dontCallStateChanged: bool = False):
        self.triggered = state
        if self.radioGroup is not None:
            if not radioGroup_dontCallStateChanged:
                self.radioGroup.state_changed(self, self.triggered)

    def display(self, screen):
        w = self.rect.width * self.scale
        h = self.rect.height * self.scale
        radius = min(w, h) // 2 - 2
        cx = self.rect.centerx
        cy = self.rect.centery
        pygame.draw.circle(screen, self.color, (cx, cy), radius, 2)
        if self.triggered:
            inner_r = max(1, radius - 4)
            pygame.draw.circle(screen, self.color, (cx, cy), inner_r)
