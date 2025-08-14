
# Step 1: Create an empty list
my_list = []
print(my_list)

# Step 2: Append elements to the list
print("Before Append:", my_list)
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print("After Append:", my_list)

# Step 3: Insert 15 at the second position (index 1)
my_list.insert(1, 15)
print(my_list)

# Step 4: Extend the list with [50, 60, 70]
my_list = [10, 15, 20, 30, 40]
my_list1 = [50, 60, 70]
my_list.extend(my_list1)
print("List after append:", my_list)

# Step 5: Remove the last element
my_list.pop()
print(my_list)

# Step 6: Sort the list in ascending order
my_list.sort()
print(my_list)

# Step 7: Find and print the index of value 30
index_of_30 = my_list.index(30)
print("Index of 30:", index_of_30)


