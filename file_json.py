import json
setting={"theme": "Red","volume": 7}
with open("setting.json","w") as f:
    json.dump(setting,f)
with open("setting.json","r") as f:
    loaded=json.load(f)
    print(loaded["theme"])
