def to_hex(text):
	data = text.encode()
	return data.hex()

print(to_hex("password123"))
