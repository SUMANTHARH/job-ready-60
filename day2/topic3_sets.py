tags = {"python","sql","data science","python"}
print(tags)  # Printing the set of tags

#Cleaning the duplicates from the list

raw_user = [101,102,103,101,104,102,103,105]
print("before cleaning duplicates:", raw_user)  # Printing the list of user IDs before removing duplicates
unique_user =list(set(raw_user))  # Converting the list to a set to remove duplicates and then back to a list
print("after cleaning duplicates:", unique_user)  # Printing the list of unique user IDs after removing duplicates

#Adding and removing elements from the set

tags.add("java")  # Adding "java" to the set of tags
tags.add("python")  # Adding "python" to the set of tags (no effect since "python" is already in the set)

tags.discard("ai")  # Removing "ai" from the set of tags (no effect since "ai" is not in the set)
tags.remove("data science")  # Removing "data science" from the set of tags
print(tags)  # Printing the updated set of tags

#comparing two sets

oct_users = {101, 102, 103, 104}
nov_users = {103, 104, 105, 106}

# 1. INTERSECTION (&): Who stayed in BOTH months? (Retained users)
print("Retained:", oct_users & nov_users)         # {103, 104}

# 2. DIFFERENCE (-): Who was in Oct, but LEFT in Nov? (Churned users)
print("Churned:", oct_users - nov_users)          # {101, 102}

# 3. DIFFERENCE (-): Who joined NEW in Nov? (New users)
print("New users:", nov_users - oct_users)        # {105, 106}

# 4. UNION (|): All unique users across BOTH months combined
print("All unique:", oct_users | nov_users)       # {101, 102, 103, 104, 105, 106}

#practice sets

day1_attendees = ["Sumanth", "Rahul", "Anita", "Rahul"]
day2_attendees = ["Anita", "Vikram", "Sumanth", "Vikram"]

s1 = set(day1_attendees)
s2 = set(day2_attendees)

print("Attended both days:", s1 & s2)
print("Missed Day 2:", s1 - s2)
print("Joined on Day 2:", s2 - s1)