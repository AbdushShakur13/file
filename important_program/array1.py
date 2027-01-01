numbers = []

n = int(input("How many elements? "))

for i in range(n):

    num = int(input("Enter number: "))

    numbers.append(num)

print("Array Elements:", numbers)

print("First Element:", numbers[0])

print("Last Element:", numbers[-1])

print("Total Elements:", len(numbers))