def bubble_sort(arr):
  
    n = len(arr)
    
    # Traverse through all array elements
    for i in range(n):
        swapped = False
        
        # Last i elements are already in place
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    
    return arr


# Example usage
if __name__ == "__main__":
    numbers = [64, 34, 25, 12, 22, 11, 90]
    print("Original array:", numbers)
    
    sorted_numbers = bubble_sort(numbers.copy())
    print("Sorted array:", sorted_numbers)
    
    # Another example
    names = ["banana", "apple", "cherry", "date"]
    print("\nOriginal names:", names)
    
    sorted_names = bubble_sort(names.copy())
    print("Sorted names:", sorted_names)
