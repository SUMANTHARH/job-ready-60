# # Defining the function (building the machine)
# def add_gst(amount, tax_rate=0.18):
#     total = amount + (amount * tax_rate)
#     return round(total, 2)

# # Calling the function (using the machine)
# bill1 = add_gst(1000)           # Uses default tax_rate=0.18 -> 1180.0
# bill2 = add_gst(1000, 0.05)     # Overrides tax_rate to 0.05 -> 1050.0
# print(bill1, bill2)

# def broken_add(a, b):
#     print(a + b)        # Shows 15 on screen, but returns None!

# def working_add(a, b):
#     return a + b        # Hands 15 back to your program!

# x = broken_add(10, 5)   # x is None! (x + 5 would crash!)
# y = working_add(10, 5)  # y is 15! (y + 5 = 20)


# print(y+5)  # Output: 20
# print(y+5)  # Output: 20


# def analyze_oreders(amounts):
#     total = sum(amounts)
#     count = len(amounts)
#     average = round(total / count, 2)
#     return total, count, average

# total_amount, order_count, avg_amount = analyze_oreders([450, 1200, 300, 850])
# print(f"Total: {total_amount}, average: {avg_amount}, count: {order_count}")


# def calculate_discount(price, discount_pct=10, is_member=False):
#     if is_member:
#         discount_pct += 5  # Members get an additional 5% discount
#     final_price = price - (price * discount_pct / 100)
#     saved = price - final_price
#     return round(final_price, 2), round(saved, 2)

# pay, you_saved = calculate_discount(2000, is_member=True)
# print(f"Pay: {pay}, You saved: {you_saved}")


def summarize_scores(student_name, *marks, **meta):
    avg = round(sum(marks) / len(marks), 2) if marks else 0
    return {
        "student": student_name,
        "average": avg,
        "details": meta
    }

report = summarize_scores("Sumanth", 85, 90, 92, batch="Job-Ready-60", city="Bengaluru")
print(report)