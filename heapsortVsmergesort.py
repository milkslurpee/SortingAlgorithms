import random
import time
import heapq
# Merge sort implementation
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0

    # Merge two sorted lists
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Append remaining elements
    result.extend(left[i:])
    result.extend(right[j:])

    return result


# Your jacksort function (already optimized)

def heapsort(arr):
    sorted_arr = []
    for i in range(len(arr)):
        heapq.heappush(arr, arr[i])
    for i in range(1, len(arr)):
        sorted_arr.append(heapq.heappop(arr))
    return sorted_arr


# Function to compare jacksort and merge_sort
def compare_sorts(arr):
    arr_copy = arr.copy()

    # Time jacksort
    start = time.time()
    h_sorted = heapsort(arr)
    heapsort_time = time.time() - start

    # Time merge_sort
    start = time.time()
    m_sorted = merge_sort(arr_copy)
    merge_sort_time = time.time() - start

    # Verify correctness
    correct = h_sorted == m_sorted

    print(f"Array size: {len(arr)}")
    print(f"heapsort time: {heapsort_time:.6f} seconds")
    print(f"Merge sort time: {merge_sort_time:.6f} seconds")
    print(f"Jacksort correct? {'Yes' if correct else 'No'}")

    return heapsort_time, merge_sort_time, correct


# Example usage
if __name__ == "__main__":
    arr = [random.randint(1, 3000000) for _ in range(3000000)]
    compare_sorts(arr)
