import random
import heapq

def heapsort(arr):
    sorted_arr = []
    for i in range(len(arr)):
        heapq.heappush(arr, arr[i])
    for i in range(1, len(arr)):
        sorted_arr.append(heapq.heappop(arr))
    return sorted_arr
arr = [random.randint(1, 1000) for _ in range(1000)]
print(heapsort(arr))