def binary_search_recursive(arr, target, low, high):
    if low> high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, high)
    else :
        return binary_search_recursive(arr, target, low, mid -1 )
numbers = [1,3,5,7,9,11,13]
print(binary_search_recursive(numbers, 13, 0, len(numbers) - 1))