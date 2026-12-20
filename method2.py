class counter:
    def start(self):
        self.count=0
    def increase(self):
        self.count += 1
    def value(self):
        print(self.count)
c=counter()
c.start()
c.increase()
c.increase()
c.increase()
c.value()
