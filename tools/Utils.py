import pygame
from Widgets import GUI_ids

def operat(button, x=None, y=None, absolute_x=None, absolute_y=None):
    """
        Call this when heard pygame.MOUSEBUTTONDOWN
        or pygame.MOUSEWHEEL
        :arg: event.button
        :return: None
    """
    global GUI_ids
    if button == -1:
        keys = (False, False, False, False, False, absolute_x, absolute_y, x, y)
    elif button == 1:
        keys = (True, False, False, False, False, absolute_x, absolute_y, x, y)
    elif button == 2:
        keys = (False, True, False, False, False, absolute_x, absolute_y, x, y)
    elif button == 3:
        keys = (False, False, True, False, False, absolute_x, absolute_y, x, y)
    elif button == 4:
        keys = (False, False, False, True, False, absolute_x, absolute_y, x, y)
    elif button == 5:
        keys = (False, False, False, False, True, absolute_x, absolute_y, x, y)
    else:
        raise pygame.error(f"The event.button is not valid value! Current button value: {button}")

    for key in GUI_ids.keys():
        value = GUI_ids.get(key)
        if button == -1:
            value[0]._mouse_wheeled(keys, value[1])
        result = value[0].is_clicked()
        if not result[0]: continue
        if result[0]:
            value[0]._mouse_clicked(keys, value[1])
            break


def get_surface_from_text(text: str,
                          font: str = 'Arial', size: int = 20,
                          antialias: bool = True, color: tuple[int, int, int] = (255, 255, 255), ) \
        -> pygame.surface.Surface:
    font = pygame.font.SysFont(font, size)
    return_text = font.render(text, antialias, color)
    return return_text
