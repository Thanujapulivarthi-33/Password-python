def product_digits(n):
    if n < 10:
        return n
    return (n % 10) * product_digits(n // 10)

print(product_digits(1234))





def binary_search(arr, low, high, target):

    if low > high:
        return -1

    mid = (low + high)//2

    if arr[mid] == target:
        return mid

    elif target < arr[mid]:
        return binary_search(arr, low, mid-1, target)

    else:
        return binary_search(arr, mid+1, high, target)


arr = [10,20,30,40,50,60,70]

result = binary_search(arr,0,len(arr)-1,60)

print(result)




def binary_search(arr, target):

    low = 0
    high = len(arr)-1

    while low <= high:

        mid = (low + high)//2

        if arr[mid] == target:
            return mid

        elif target < arr[mid]:
            high = mid - 1

        else:
            low = mid + 1

    return -1


arr = [10,20,30,40,50,60,70]

result = binary_search(arr,50)

print(result)