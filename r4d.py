names = []
with open("users.txt", "r") as f:
	for line in f:
		names.append(line.strip())
with open("log.txt", "a") as f:
	f.write(f"{len(names)} users\n")
print(names)
