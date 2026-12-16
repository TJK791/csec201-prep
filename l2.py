ports = [22, 80, 443]
for p in ports:
    print(f"Checking port {p}")
print(len(ports))
print(ports[0])
print(ports[2])
print(ports[-1])
ports.append(8080)
print(ports)
print(len(ports))
