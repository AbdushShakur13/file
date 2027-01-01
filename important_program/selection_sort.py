numbers = []

n = int(input("How many numbers? "))

for i in range(n):
    num = int(input("Enter number: "))
    numbers.append(num)

print("Before Sorting:", numbers)

for i in range(n):

    min_index = i

    for j in range(i + 1, n):

        if numbers[j] < numbers[min_index]:

            min_index = j

    numbers[i], numbers[min_index] = numbers[min_index], numbers[i]

print("After Sorting:", numbers)
