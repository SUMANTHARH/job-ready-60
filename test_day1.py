# raw_data = "    amount=450rs   "
# step1 = raw_data.strip()
# step2 = step1.split("=")[1]
# step3 = step2.replace("rs","")
# final_number = int(step3)

# print(f"Cleaned number is {final_number + 50}")


# code = "ERR-404-PAGE"

# front = code[:8]
# last = code[8:]
# reversed = last[::-1]

# print(front + reversed)

# parts = code.split("-")
# parts[2] = parts[2][::-1]
# results = "-".join(parts)

# print(results)

# /-------------------

# for day in range(1,4):
#     print(f" Studing Day {day}")

#---------------------------------

retries = 3

while retries > 0:
    print(f"Trying to connect... {retries} tries left")
    retries = retries - 1     # Important: decrease retries so the loop eventually stops!