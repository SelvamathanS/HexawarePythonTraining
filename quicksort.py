def partition(arr, low, high):
    pivot = arr[high]  # Choosing the last element as pivot
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def quick_sort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)
        quick_sort(arr, low, pi - 1)   # Sort left side
        quick_sort(arr, pi + 1, high)  # Sort right side

# Example usage
data = [10, 7, 8, 9, 1, 5]
quick_sort(data, 0, len(data) - 1)
print("Quick Sorted:", data)
