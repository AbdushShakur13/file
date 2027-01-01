# Merge Two Sorted Lists

# Take input from user
list_a = list(map(int, input("Enter List A: ").split()))
list_b = list(map(int, input("Enter List B: ").split()))

# Check whether lists are sorted
if list_a != sorted(list_a) or list_b != sorted(list_b):
    print("Error: Lists must be in ascending order.")

else:
    i = 0
    j = 0
    merged_list = []

    # Compare elements using two pointers
    while i < len(list_a) and j < len(list_b):

        if list_a[i] < list_b[j]:
            merged_list.append(list_a[i])
            i += 1

        else:
            merged_list.append(list_b[j])
            j += 1

    # Add remaining elements of List A
    while i < len(list_a):
        merged_list.append(list_a[i])
        i += 1

    # Add remaining elements of List B
    while j < len(list_b):
        merged_list.append(list_b[j])
        j += 1

    # Display result
    print("Merged List:", merged_list)