names = []
with open("blocked.txt", "r") as f:
    for line in f:
        names.append(line.strip())
with open("count.txt", "w") as f:
    f.write(f"{len(names)} blocked\n")
print(names)
