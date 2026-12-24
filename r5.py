msg = "ok"
data = msg.encode()
print(data, type(data))
print(list(data))
print(data.decode())

print(data.hex())
print(hex(111))
print(bytes.fromhex("6869"))


raw =  b"\x6f\x6b\x00\xff"
print(raw)
print(list(raw))
print(len(raw))
