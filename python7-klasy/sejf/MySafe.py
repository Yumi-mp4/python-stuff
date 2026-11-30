class MySafe:
    def __init__(self, pin):
        self.pin = pin
        self.is_open = False
        self.items = []
    def open(self, pin):
        if pin == self.pin:
            self.is_open = True
            return True
        return False
    def close(self ):
        self.is_open = False