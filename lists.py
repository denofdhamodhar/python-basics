""" 
data = [300, 208, 490, 890, 540]
print(len(data))
print(type(data))

#Note: access
print("accessing first element:", data[0])

# accessing with negative index 
print("Last-first element:", data[-1])
print("Last-second element:", data[-2])

# accessing only particular elements
print("Print the elements from index 1 to index 3 ")
print("The order is:", data[1:4]) # [first : lastnumber] assume as lastnumber - 1 => print upto lastnumber - 1 
print("With negative index :") # last index is NOT included
print(data[-4:-1]) # same as here -1 means assume as "-2 position" don't go for -1

#Note:Change/update and add

#Change/update the values or content in the list
data[1] = "Mangores fruit"
print("Updated at index 1 in view it was second item:")
print(data)

#change the group of elements with custom data but with list []
print("Grouply change the data:")
print(data)
data[0:2] = [46789, 98760, "a"] 
print(data, "\nLength of the list:", len(data))

# insert => wherever we want to add we can add at that index
data.insert(2, "add")
print("Inserted 'add' at index 2")
print(data)

#append => add the data at end => single element
data.append("Ramayan")
print("Appended data:", data)

#extend => append the data at end with another list
#we can add any type of collection like tuples to list with extend
flowers_data = ["rose", "sun flower", "Malepoovu roi"]
data.extend(flowers_data)
print("new data:",data)

#Note: remove
data.append("a") # Now two 'a's were present
data.remove("a") # after we use remove only one "a" first was removed from the strat.
print("only first 'a' was removed from list: \n ", data)

#remove specific index => pop will used here
data.pop(0)
print("custom index element was removed by pop: \n",data)
#only last element was removed
data.pop() 
print("last element in list was removed: \n",data)

# del also removed specific index
del data[0]
#remove specific index 
print("custom index element was removed by pop: \n",data)

#How to remove all elements and get empty list
print("The list data was cleared and gives empty list:\n")
data.clear()

 """

# Loop
# loop the list
numerical_data = [10, 30, 8, 90, 100]
strings_data = ["Machilipatnam", "Guntur", "vishakapatnam", "Warngal", "Hyderabad"]

for value in numerical_data:
    print(value, end=" ")
print("\n")

# loop with index
for i in range(len(numerical_data)): # range(6) => 0,1,2,3,4,5
    print(numerical_data[i], end=" ")
print("\n")

# loop with while -- pending


# Sort
# Just reverse order
numerical_data.reverse()
print("Reverse the list:", numerical_data)

# Sort => acesnding order, sort will work on alphabetic also but first capitals, then small letters
numerical_data.sort()
print("sorted list:", numerical_data)

# Sort => descending order
numerical_data.sort(reverse=True)
print("decesnding sorted list:", numerical_data)


# Copy 
first_copied_data = strings_data.copy() # copy fn
print("first_copied_data:", first_copied_data)

second_copied_data = list(first_copied_data) # list( list_to_copy )
print("second_copied_data:", second_copied_data)

third_copy = second_copied_data[:] # [:] => slice method
print("third_copy:", third_copy)

