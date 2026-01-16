class car:
    def __init__(self):
        self.acc = False
        self.brk = False
        self.cluch = False
    def start(self):
        self.cluch = True
        self.acc = True
        print('car started..')

car1 = car()
car1.start()