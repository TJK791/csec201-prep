msg = "hi"
data = msg.encode()
print(data, type(data))
print(data.decode())
print(list(data))
print(data.hex())
print(hex(104))
print(bytes.fromhex("414243"))
