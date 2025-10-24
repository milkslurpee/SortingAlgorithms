import random

def stalinsort(arr):
    for i in range(len(arr) - 2, -1, -1):  # start from second-last to index 0
        if arr[i] > arr[i+1]:
            del arr[i]
    return arr

arr = [random.randint(1, 1000) for _ in range(1000)]
print(stalinsort(arr))