import random
import numpy as np

def faithsort(arr):
    arr = np.array(arr)  # Convert to NumPy array
    attempts = 0
    while not np.all(arr[:-1] <= arr[1:]):
        np.random.shuffle(arr)  # Use NumPy's shuffle
        attempts += 1
        if attempts % 10000 == 0:  # Show progress
            print(f"Attempt {attempts}... still having faith! 🙏")
    print(f"Miracles exist! Sorted after {attempts} attempts! ✨")
    return arr

arr = [random.randint(1, 10) for _ in range(10)]
print(faithsort(arr))