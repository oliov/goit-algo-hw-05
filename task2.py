import random


def binary_search(arr, x):
    low = 0
    high = len(arr) - 1
    mid = 0
    turn = 1
    upper_bound = arr[-1]
 
    while low <= high:
 
        mid = (high + low) // 2
 
        if arr[mid] < x:
            low = mid + 1
 
        elif arr[mid] > x:
            upper_bound = arr[mid]
            high = mid - 1
 
        else:
            return (turn, arr[mid]) 
 
        turn += 1
    return (turn, upper_bound)


numbers_1k = sorted([random.uniform(1.0, 999.99) for i in range(90)])
print(numbers_1k)
to_find = random.choice(numbers_1k)

turns, upper = binary_search(numbers_1k, to_find)
print(f"turns to find number {to_find}: {turns}. The upper bound: {upper}")

turns, upper = binary_search(numbers_1k, 128)
print(f"turns to find number 128: {turns}. The upper bound: {upper}")
