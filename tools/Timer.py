import pygame

class Timer:
    def __init__(self, time):
        """
        A timer in event loop
        :param time: It is a tick. Example: 1.5 second * 1000 = 1500 tick
        """
        self.time = time
        self.tick = 0.0

    def start(self):
        self.tick = pygame.time.get_ticks()

    def check(self):
        if pygame.time.get_ticks() - self.tick >= self.time:
            return True
        return False

    def convert(self, second : float):
        self.time = int(second * 1000)
        return self.time
