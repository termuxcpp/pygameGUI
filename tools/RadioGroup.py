import pygame
from RadioButton import RadioButton

class RadioGroup(object):
    def __init__(self, radioButtonArgs: tuple[tuple, ...], screen: pygame.Surface):
        self.radioButtonArgs = radioButtonArgs[0]
        self.screen = screen
        self.__radioButtonList: list[RadioButton] = []
        for argument in radioButtonArgs:
            self.__radioButtonList.append(RadioButton(*argument, radioGroup=self))

    def display(self):
        for args in self.__radioButtonList:
            args.display(self.screen)

    def set_state(self, index: int, state: bool):
        try:
            self.__radioButtonList[index].set_state(state)
        except IndexError as e:
            raise pygame.error("From pygame_GUI module, RadioGroup.set_state, Error: you give me index is out of range"
                               f"\nMax available index is: {self.getArgsLength()}")

    def state_changed(self, youSelf: RadioButton, triggered: bool):
        for args in self.__radioButtonList:
            if args != youSelf:
                args.set_state(False, True)

    def __all_not_choice(self):
        all_not_choice = True
        for radio in self.__radioButtonList:
            if radio.triggered:
                all_not_choice = False
                break

        return all_not_choice

    def get_state(self, index: int = -1) -> bool | list:
        if index == -1:
            temp = []
            for obj in self.__radioButtonList:
                temp.append(obj.get_state())
            return temp
        else:
            try:
                return self.__radioButtonList[index].get_state()
            except IndexError:
                raise pygame.error(
                    "From pygame_GUI module, RadioGroup.get_state, Error: you give me index is out of range"
                    f"\nMax available index is: {self.getArgsLength()}")

    def _destroy(self, index: int = -1) -> None:
        if index == -1:
            for button in self.__radioButtonList:
                button._destroy()
        else:
            try:
                self.__radioButtonList[index]._destroy()
            except IndexError:
                raise pygame.error(
                    "From pygame_GUI module, RadioGroup.get_state, Error: you give me index is out of range"
                    f"\nMax available index is: {self.getArgsLength()}")

    def getArgsLength(self):
        return len(self.radioButtonArgs)
