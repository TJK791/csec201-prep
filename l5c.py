def to_hex(text):
	data = text.encode()
	return data.hex()

def from_hex(h):
	data = bytes.fromhex(h)
	return data.decode()


encoded = to_hex("password123")
print(encoded)

decoded = from_hex(encoded)
print(decoded)


with open("secret.txt", "w") as f:
	f.write(f"{encoded}\n")

with open("secret.txt", "r") as f:
	contents = f.read().strip()
	print(f"{from_hex(contents)}")

