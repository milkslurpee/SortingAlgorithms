import random
import time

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
def jacksort(arr):
    if not arr:
        return []

    max_val = max(arr)
    # array skeleton
    skeleton = [None] * (max_val + 1)
    # map to track counts
    counts = {}

    for x in arr:
        if skeleton[x] is None:
            skeleton[x] = x
            counts[x] = 1
        else:
            counts[x] += 1

    # Build final sorted array
    sorted_arr = []
    for i in range(len(skeleton)):
        if skeleton[i] is not None:
            sorted_arr.extend([i] * counts[i])

    return sorted_arr


# Function to compare jacksort and merge_sort
def compare_sorts(arr):
    arr_copy = arr.copy()

    # Time jacksort
    start = time.time()
    j_sorted = jacksort(arr)
    jacksort_time = time.time() - start

    # Time merge_sort
    start = time.time()
    m_sorted = merge_sort(arr_copy)
    merge_sort_time = time.time() - start

    # Verify correctness
    correct = j_sorted == m_sorted

    print(f"Array size: {len(arr)}")
    print(f"Jacksort time: {jacksort_time:.6f} seconds")
    print(f"Merge sort time: {merge_sort_time:.6f} seconds")
    print(f"Jacksort correct? {'Yes' if correct else 'No'}")

    return jacksort_time, merge_sort_time, correct


# Example usage
if __name__ == "__main__":
    arr = [random.randint(1, 1000000) for _ in range(1000000)]
    compare_sorts(arr)
