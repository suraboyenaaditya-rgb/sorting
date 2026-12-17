def bubble_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        # Last i elements are already in their final positions
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                # Swap using Python tuple unpacking
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        # If no swaps occurred during this pass, the list is sorted
        if not swapped:
            break
    return arr

# Example usage
numbers = [64, 34, 25, 12, 22, 11, 90]
print(bubble_sort(numbers))  # Output: [11, 12, 22, 25, 34, 64, 90]
