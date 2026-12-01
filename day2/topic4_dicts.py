user = {
    "id": 101,
    "name": "Sumanth",
    "city": "Bengaluru",
    "skills": ["Python", "SQL", "FastAPI"]
}



print(user.get("city", "Unknown"))           # "Bengaluru" (found!)
print(user.get("discount_code", "NONE"))     # "NONE" (missing, so no crash!)
user["job-ready"] = False

print(user)  # Printing the updated user dictionary with the new key-value pair

remove_val = user.pop("job-ready", None)

print(user.keys())  # Printing the keys of the user dictionary
print(user.values())  # Printing the values of the user dictionary
print(user.items())  # Printing the key-value pairs of the user dictionary


prices = {"Laptop": 55000, "Mouse": 800, "Keyboard": 1500}

for item, cost in prices.items():
    print(f"{item}: ₹{cost:,}")

tags = ["login", "payment", "login", "api", "payment", "login"]
counts = {}

for tag in tags:
    # Look up current count (0 if first time seeing this tag), then add 1
    counts[tag] = counts.get(tag, 0) + 1

print(counts)   # Output: {'login': 3, 'payment': 2, 'api': 1}


order = {
    "order_id": "ORD-901",
    "city": "Bengaluru",
    "amount": 1250
}

# Safe check for an optional coupon key
coupon = order.get("coupon", "NO_COUPON")
order["status"] = "DELIVERED"

for v in order.values():
    print(f"{v}")
print("Coupon used:", coupon)

tags = ["login", "payment", "login", "api", "payment", "login"]
counts = {}

for tag in tags:
    # Look up current count (0 if first time seeing this tag), then add 1
    counts[tag] = counts.get(tag, 0) + 1

print(counts)   # Output: {'login': 3, 'payment': 2, 'api': 1}
print(tag)