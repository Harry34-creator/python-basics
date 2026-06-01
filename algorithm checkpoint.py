def binary_search(arr, target):
    low, high = 0, len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return True
        elif arr[mid] < target:
            low = mid + 1       
        else:
            high = mid - 1     

    return False  


# Test 
print(binary_search([1, 2, 3, 5, 8], 6))  
print(binary_search([1, 2, 3, 5, 8], 5))


def power(a, b):
    result = 1
    for _ in range(b):
        result *= a
    return result

# Using Python's built-in exponentiation (alternative)
def power_builtin(a, b):
    return a ** b

print(power(3, 4))          
print(power_builtin(3, 4))  



def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):  
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j] 
    return arr

data = [29, 13, 22, 37, 52, 49, 46, 71, 56]
print(bubble_sort(data))  # [13, 22, 29, 37, 46, 49, 52, 56, 71]


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left  = merge_sort(arr[:mid])   
    right = merge_sort(arr[mid:])   

    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])    
    result.extend(right[j:])
    return result

data = [29, 13, 22, 37, 52, 49, 46, 71, 56]
print(merge_sort(data))  # [13, 22, 29, 37, 46, 49, 52, 56, 71]



def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]          
    left  = [x for x in arr if x < pivot]   
    mid   = [x for x in arr if x == pivot]  
    right = [x for x in arr if x > pivot]   

    return quick_sort(left) + mid + quick_sort(right)

data = [29, 13, 22, 37, 52, 49, 46, 71, 56]
print(quick_sort(data))  # [13, 22, 29, 37, 46, 49, 52, 56, 71]