# Program to get two lists from the user, merge them, and print the result

# list1 = input("Enter the first list : ").split()
# list2 = input("Enter the second list : ").split()

# merged_list = list1 + list2

# print("Merged list:", merged_list)


# Program to get a string from the user, check if it is a palindrome, and print the result

# str = input("Enter a string to check if it is a palindrome: ").lower()

# if str != str[::-1]:
#     print("The string is not a palindrome.")
    
# else:
#     print("The string is a palindrome.")
    

# Program to multiply two matrices and print the result
matrixA = []
print("Enter the elements of the first matrix (3x3):")
for i in range(3):
    row = []
    for j in range(3):
        element = int(input(f"Enter element [{i}][{j}]: "))
        row.append(element)
    matrixA.append(row)

matrixB = []
print("Enter the elements of the second matrix (3x3):")

for i in range(3):
    row = []
    for j in range(3):
        element = int(input(f"Enter element [{i}][{j}]: "))
        row.append(element)
    matrixB.append(row)

result = []
for i in range(3):
    row = []
    for j in range(3):
        sum = 0
        for k in range(3):
            sum += matrixA[i][k] * matrixB[k][j]
        row.append(sum)
    result.append(row)

print("Resultant matrix:")
for row in result:
    print(row)