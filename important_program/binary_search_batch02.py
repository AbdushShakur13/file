# Fibonacci Series Program

# Take input from user
n = int(input("Enter the value of N: "))

# Check invalid input
if n < 1:
    print("Invalid input. N must be 1 or more.")

else:
    # Initialize first two numbers
    first = 0
    second = 1

    print("Fibonacci Series:")

    # Generate Fibonacci series
    for i in range(n):

        print(first, end=" ")

        # Calculate next number
        next_num = first + second

        # Update values
        first = second
        second = next_num