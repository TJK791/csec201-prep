def is_admin(user):
	return user == "root"

print(is_admin("root"))
print(is_admin("tyler"))

def should_block(user, fails):
    if fails >= 3:
        return f"Block {user}"
    return f"Allow {user}"

print(should_block("bob", 5))
print(should_block("alice", 1))
