msg = "hi"
data = msg.encode()
print(data, type(data))
print(data.decode())
print(list(data))
print(data.hex())
print(hex(104))
print(bytes.fromhex("414243"))
raw = b"\x41\x42\x00\xff"
print("")
print(raw)
print(list(raw))
print(len(raw))
