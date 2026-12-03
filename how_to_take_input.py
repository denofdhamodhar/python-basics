# Ask user to enter the name 
user_name = input("Enter the name:")

# Ask user to enter the age 
age = input("Enter the age:")
try:
    print(f"user is {user_name}\nEligible for{age > 18}")
except Exception as e:
    print(e)
    pass

# here type error occured because we are compare between str and int 
# age is should a integer not a string we are taking input as str
# fix 
new_age = int(input("Enter the age: "))
#here type conversion done from str to int 
print(f"{new_age > 18} Eligible for voting")

# If the user types: John 25, mostly used in taking input the list from terminal 
name, age = input("Enter name and age separated by a space: ").split()
print(f"Name: {name}, Age: {age}")