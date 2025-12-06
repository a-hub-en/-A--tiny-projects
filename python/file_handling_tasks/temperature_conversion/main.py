file = "config.txt"

with open(file, "r") as f:
    lines = f.readlines()

config = {}
for line in lines:
    key, value = line.strip().split("=")
    config[key] = value

mode = config["mode"]
value = int(config["value"])

if mode == "CtoF":
    output = (value * 9 / 5) + 32
    print(f"{value}C = {output}F")
elif mode == "FtoC":
    output = (value - 32) * 5 / 9
    print(f"{value}F = {output}C")
else:
    print("Unknown mode in config file")