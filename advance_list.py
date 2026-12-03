import math
# List with numbers
Nums_1_to_10 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

#Sum of the numbers in an array
total_sum = 0 #initalization is complusory
for i in Nums_1_to_10:
    total_sum += i
print("Total sum of numbers from 1 to 10:", total_sum)

#Average of the array
#Average is not a middle number, it is calculated by sum of low and high values divided by total we find one number main number 
#based on that we calculate overall average to decided it is good or not 
average = total_sum / len(Nums_1_to_10)
print("Average number from 1 to 10:", average)

#Meadin of the array --- peding before do this learn operators
# 1. sort the list in acesding order
# 2. if odd one formula, if even another formula 
list_of_numericals = [40, 80, 20, 65, 21, 5, 6]
print("list_of_numericals:", list_of_numericals)
length_of_numerical_data = len(list_of_numericals)
list_of_numericals.sort()
print("Sorted list:", list_of_numericals)
print("Length of list_of_numericals:", len(list_of_numericals))
mid = 0
if(length_of_numerical_data%2 != 0):
    # 7 + 1 / 2 => 8/2 = 4 ( og )
    # but array index start from 0 so
    # n/2 = 3.5 = round the 3.5 = 3 
    mid = math.floor(length_of_numerical_data/2) 
    print("Median is:", list_of_numericals[mid])
else:
    # (two mid indexes by 2 => in simple average of mid two positions)
    # (n/2) + (n/2 + 1) / 2 => og formula => 4, 5
    # (n/2) - 1 + (n/2) => in code => 4-1 = 3, 4
    mid1 = (length_of_numerical_data//2) - 1 
    mid2 = length_of_numerical_data//2
    mid = (list_of_numericals[mid1] + list_of_numericals[mid2]) / 2 # (values of both positions added) / 2
    print("Median is:", mid)
