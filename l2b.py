services = {22: "ssh", 80: "http", 443: "https"}
print(services[80])
services[21] = "ftp"
print(services)
for port, name in services.items():
    print(f"{port} -> {name}")
