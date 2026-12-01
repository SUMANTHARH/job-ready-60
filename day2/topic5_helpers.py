roles = ["Data Analyst", "AI/ML Engineer", "Backend Developer"]

for index, role in enumerate(roles, start=1):   # start=1 counts 1, 2, 3 instead of 0, 1, 2
    print(f"Track {index}: {role}")

tags = [("login", 3), ("api", 1), ("payment", 2)]

# Sort by the count (index 1 of each tuple), highest first (reverse=True):
top_tags = sorted(tags, key=lambda item: item[1], reverse=True)
print(top_tags)   # Output: [('login', 3), ('payment', 2), ('api', 1)]