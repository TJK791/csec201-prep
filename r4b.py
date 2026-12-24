names = []
with open("users.txt", "r") as f:
	for line in f:
		names.append(line.strip())
print(names)
