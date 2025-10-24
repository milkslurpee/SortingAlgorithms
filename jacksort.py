import random

import random

def jacksort(arr):
    if not arr:
        return []

    # Step 1: Find max value
    max_val = max(arr)

    # Step 2: Append null elements until array is twice max value length
    target_length = 2 * max_val
    extended_arr = arr + [None] * (target_length - len(arr))

    # Step 3: Process elements with some transformation
    result = []
    for i, elem in enumerate(extended_arr):
        if elem is not None:
            # "element = array + half max value" - interpreting this
            new_value = elem + (max_val // 2)
            result.append(new_value)
        # else: skip None elements?

    return result


# Example usage
arr = [random.randint(1, 10000) for _ in range(50)]
print("Original:", arr)
sorted_arr = jacksort(arr)
print("Sorted:", sorted_arr)



# Example usage
arr = [random.randint(1, 10000) for _ in range(100000)]
print(arr)
sorted_arr = jacksort(arr)
print(sorted_arr)
