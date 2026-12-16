text = "admin"
data = text.encode()
print(data.hex())
print(list(data))
back = bytes.fromhex("61646d696e")
print(back.decode())
