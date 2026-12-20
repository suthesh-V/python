class user:
    def set_name(self,name):
        self.name=name
    def greet(self):
        print("Hi",self.name)
u=user()
u.set_name("Suthesh")
u.greet()
