greets = "Hello! world"
print(greets)

# assign values in different types 

# -> many values to many variables 
x, y, z = "Maths", "Physics", "Chemistry"
print("x is:" + x + "," + "y is :" + y + "," + "z is:" + z)

# -> one value to many variables 
a = b = c = "Apple"
print(a, b, c)

# unpack list / array to many variables 
fruits = ["Mango", "Apple", "Banana"]
first_fruit, second_fruit, third_fruit = fruits
print(first_fruit, second_fruit, third_fruit)