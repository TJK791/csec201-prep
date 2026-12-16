services = {22: "ssh", 80: "http"}
found = [22, 80]
found.append(443)
services[443] = "https"
for p in found:
    print(f"{p} is {services[p]}")
target = ("10.0.0.5", len(found))
print(target)
