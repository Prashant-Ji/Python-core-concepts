def quick_sort(arr):

    if len(arr) <= 1:
        return arr
    
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    return quick_sort(left) + middle + quick_sort(right)


def quick_sort_inplace(arr, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    
    if low < high:
        pivot_index = partition(arr, low, high)
        quick_sort_inplace(arr, low, pivot_index - 1)
        quick_sort_inplace(arr, pivot_index + 1, high)
    
    return arr


def partition(arr, low, high):

    pivot = arr[high]
    i = low - 1
    
    for j in range(low, high):
        if arr[j] < pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


# Example usage
if __name__ == "__main__":
    numbers = [64, 34, 25, 12, 22, 11, 90, 88]
    print("Original array:", numbers)
    
    sorted_numbers = quick_sort(numbers.copy())
    print("Sorted array (simple approach):", sorted_numbers)
    
    # In-place sorting
    numbers_copy = numbers.copy()
    quick_sort_inplace(numbers_copy)
    print("Sorted array (in-place approach):", numbers_copy)
    
    # Another example with strings
    names = ["banana", "apple", "cherry", "date", "elderberry"]
    print("\nOriginal names:", names)
    
    sorted_names = quick_sort(names.copy())
    print("Sorted names:", sorted_names)
