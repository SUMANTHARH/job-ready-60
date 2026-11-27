# cities = ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"]

# print(cities[-1])  # Accessing the last element using negative indexing
# print(cities[1:4])  # Slicing the list to get elements from index 1 to 3
# print(cities[::-1])  # Reversing the list using slicing
# print(cities[::2])  # Accessing every second element in the list
# print(cities[1:])  # Slicing the list to get elements from index 1 to the end
# print(cities[:3])  # Slicing the list to get elements from the start to index 2
# print(cities[-3:])  # Slicing the list to get the last three elements
# print(cities[::-2])  # Slicing the list to get all elements except the last two

# print("New York" in cities)  # Checking if "New York" is in the list
# print("Miami" not in cities)  # Checking if "Miami" is not in the list
# print(len(cities))  # Getting the length of the list
# print("mysuru" in cities)  # Checking if "mysuru" is in the list

# cities.append("koppal")  # Adding a new city to the end of the list
# cities.insert(2, "kanakagiri")  # Inserting a new city at index 2
# cities.extend(["hubballi", "mysuru"])  # Extending the list with multiple new cities

# print(cities)  # Printing the updated list of cities

# cities.pop()  # Removing the last city from the list
# cities.remove("New York")  # Removing "New York" from the list
# deleted = cities[1]  # Storing the city at index 1
# del cities[1]  # Deleting the city at index 1
# print(deleted)  # Printing the deleted city
# print(cities)  # Printing the list after removing the last city

scores = [85, 90, 78, 92, 88]
new_scores=sorted(scores)  # Sorting the scores in ascending order
print(new_scores)  # Printing the sorted scores
scores.sort(reverse=True)  # Sorting the scores in place in descending order
print(scores)  # Printing the sorted scores

orders = [450, 1200, 300, 850]
total=0

for amount in orders:
    if amount > 500:        
        total += amount  # Adding each order amount to the total
print(f"Total of orders greater than 500: {total}")  # Printing the total of orders greater than 500

tasks = ["SQL", "Python", "Git"]
print("initial tasks:", tasks)  # Printing the initial list of tasks
tasks.append("Docker")  # Adding "Docker" to the list of tasks
tasks.insert(1, "Linux")  # Inserting "Linux" at index 1
tasks.remove("Git")  # Removing "Git" from the list of tasks

print("updated tasks:", tasks)  # Printing the updated list of tasks
print("sorted tasks:", sorted(tasks))  # Printing the sorted list of tasks without modifying the original list
print("first two tasks:", tasks[:2])  # Printing the first two tasks in the list