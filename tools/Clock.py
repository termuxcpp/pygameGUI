import datetime

class Clock:
    def __init__(self):
        self.datetime = datetime.datetime.now()

    def update(self):
        self.datetime = datetime.datetime.now()

    def now(self):
        return self.datetime

    def __eq__(self, value: object) -> bool:
        try:
            if value.datetime == self.datetime:
                return True
            return False
        except AttributeError:
            return False
