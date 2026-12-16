def load(filename):
	names = []
	with open(filename, "r") as f:
		for line in f:
			names.append(line.strip())
	return names


print(load("blocked.txt"))
