def binary_search(values, target):
    low = 0
    high = len(values) - 1
    steps = 0

    while low <= high:
        mid = (low + high) // 2
        steps += 1

        print("Middle value checked:", values[mid])

        if values[mid] == target:
            return mid, steps

        elif values[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return -1, steps


# Main Program
try:
    numbers = list(map(int, input("Enter sorted integers: ").split()))

    target = int(input("Enter search number: "))

    # Check empty list
    if not numbers:
        print("List cannot be empty.")

    # Check ascending order
    elif numbers != sorted(numbers):
        print("Invalid input! List is not sorted.")

    else:
        position, steps = binary_search(numbers, target)

        if position != -1:
            print("Found at position:", position + 1)
            print("After", steps, "steps")
        else:
            print("Not found")
            print("After", steps, "steps")

except ValueError:
    print("Invalid input! Please enter integers only.")