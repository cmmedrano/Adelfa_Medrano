# CHRIZZIA JILLIAN M. MEDRANO
# 8-ADELFA
# 11-24-2026
# Activity 2 – School Canteen Order Manager

food = []
for i in range (5):
    food.append(input(f"Enter Order {i + 1}: "))
print(f"Original Orders: {food}")
food.append(input("Enter additional order: "))
print(f"Updated Orders: {food}")
yummy = input("Enter priority order: ")
food.insert(0, yummy)
print(f"Updated Orders: {food}")
search = input("Search for an order: ")
print(f"Number of Occurrences: {food.count(search)}")
print(f"First Index: {food.index(search)}")


remove = input("Remove an order: ")
food.remove(remove)
print(f"Updated Orders: {food}")

last = input("Last order to remove: ")
food.remove(last)

print(f"Updated Orders: {food}")
print(f"Total Remaining Orders: {len(food)}")
