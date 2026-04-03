def binary_search(arr,target):
    it = 0
    low, high = 0, len(arr)-1
    while low <= high :
        it = it+1
        mid = (low+ high) //2
        if arr[mid] == target:
            print(mid)
            break
        elif arr[mid] > target:
            high = mid - 1
        else:
            low = mid + 1
    print("iterations: ",it)
numbers = [1,3,5,7,9,11,13]
binary_search(numbers, 7)
binary_search(numbers, 13)