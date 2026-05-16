#Write a program that defines one list and reads one integer r. Then, it builds a dictionary whose keys are numbers in the range [0, r-1], and whose values are lists of numbers from the input list that, when divided by r, produce the given key (\% operation)
#Print the resulting dictionary.
#For example, for the list
#lst = [3, 78, 34, 123, 17, 19, 23, 76, 89]
#and r = 5, we should get

#3 -> [3, 78, 123, 23]
#4 -> [34, 19, 89]
#2 -> [17]
#1 -> [76]


lst = [3, 78, 34, 123, 17, 19, 23, 76, 89]

r = int(input("Enter r: "))

result_dict = {}

for num in lst:
    key = num % r
    if key not in result_dict:
        result_dict[key] = []
    result_dict[key].append(num)

for key in result_dict:
    print(f"{key} -> {result_dict[key]}")