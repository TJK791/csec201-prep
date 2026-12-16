users = {"alice":5, "bob":0, "carol":12}
inactive = []
for user, logins in users.items():
	if logins == 0:
		inactive.append(user)
	print(f"{user}: {logins} logins")
print(f"{inactive} {len(inactive)}")
