def load(filename):
	names = []
	with open(filename, "r") as f:
		for line in f:
			names.append(line.strip())
	return names

def save(filename, names):
	with open(filename, "w") as f:
		for name in names:
			f.write(f"{name}\n")

print(load("blocked.txt"))
print(save("names.txt", ["tyler", "james", "kenny"]))
