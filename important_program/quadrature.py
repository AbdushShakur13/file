import math

a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))

if a == 0:

    print("Not a Quadratic Equation")

else:

    d = b**2 - 4*a*c

    if d > 0:

        root1 = (-b + math.sqrt(d)) / (2*a)
        root2 = (-b - math.sqrt(d)) / (2*a)

        print("Two Real Roots:", root1, root2)

    elif d == 0:

        root = -b / (2*a)

        print("Equal Roots:", root)

    else:

        real = -b / (2*a)
        imaginary = math.sqrt(-d) / abs(2*a)

        print("Complex Roots:")
        print(real, "+", imaginary, "i")
        print(real, "-", imaginary, "i")
