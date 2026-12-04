try:
    age=int(input("Age:"))
    if age<0:
        raise ValueError("Age cannot be in Negative")
    print("valid Age:",age)
except ValueError as e:
    print("Error:",e)
