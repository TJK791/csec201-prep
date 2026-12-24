word = "root"
data = word.encode()
print(data.hex())
print(list(data))
print(len(data))
back = bytes.fromhex("726f6f74")
print(back.decode())
