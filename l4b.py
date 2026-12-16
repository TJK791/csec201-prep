with open("blocked.txt", "r") as f:
	for line in f:
		print(f"[{line}]")
		print(f"[{line.strip()}]")


