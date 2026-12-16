def count_failed(attempts):
	three_plus = []
	for user, failed in attempts.items():
		if failed >= 3:
			three_plus.append(user)
	return three_plus

def report(user, fails):
	return f"{user}: {fails} failed logins"


users = {"alice": 1, "bob": 5, "carol": 3}
three_plus = count_failed(users)
print(three_plus)
for user in three_plus:
	print(report(user, users[user]))



