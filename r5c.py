def describe(text):
	return f"{text} -> {text.encode().hex()} ({len(text.encode())} bytes)"


words = ["root", "admin", "ok"]
with open("bytes_log.txt", "a") as f:
	for word in words:
		f.write(f"{describe(word)}\n")

with open("bytes_log.txt", "r") as f:
	for line in f:
		print(line.strip())

print(bytes.fromhex("6e696365").decode())


