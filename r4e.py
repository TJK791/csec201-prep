def log_login(user):
	with open("logins.txt", "a") as f:
		f.write(f"login: {user}\n")

log_login("alice")
log_login("bob")
log_login("alice")


with open("logins.txt", "r") as f:
	for line in f:
		print(line.strip())

