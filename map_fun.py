#Map
price= [100,150,90,110]
discount= list(map(lambda p: round(p*1.2,2),price))
print(discount)
