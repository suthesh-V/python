class Student:
    pass
names = ['Suthes','Anu','Abdul','jagan']
students=[]
for n in names :
    s = Student()
    s.name = n
    students.append(s)
for s in students:
    print(s.name)
