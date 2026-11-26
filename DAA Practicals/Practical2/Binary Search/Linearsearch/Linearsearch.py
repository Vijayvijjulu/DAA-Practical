def linear_search(arr, target):
    n = len(arr)

    for i in range(n):
        if arr[i] == target:
            return i

    return -1


# Main program
arr = [10, 20, 30, 40, 50, 60, 70]
target = 40

print("Array:", arr)

result = linear_search(arr, target)

if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")