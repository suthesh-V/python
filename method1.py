class student:
    def set_details(self,name,age):
        self.name=name
        self.age=age
    def show(self):
        print(self.name,"-",self.age)
s=student()
s.set_details("Ravi",21)
s.show()
