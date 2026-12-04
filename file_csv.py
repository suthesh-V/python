import csv
rows=[["Name","Mark"],["Suthesh",98],["Abdul",95],["Ahok",99],["jagan",95]]
with open("mark.csv","w",newline="") as f:
    csv.writer(f).writerow(rows)
with open("mark.csv","r") as f:
        for r in csv.reader(f):
            print(r)
