with open("user.txt","r") as f:
    text=f.read()
    print("Words:",len(text.split()))
