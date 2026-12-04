try:
    with open("config.txt") as f:
        print(f.read())
except FileNotFoundError:
    print("Config file not found, using default")
