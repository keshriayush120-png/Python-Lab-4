import numpy as np

# Read input
n = int(input())
numbers = list(map(int, input().split()))

# Create NumPy array
arr = np.array(numbers)

# Display maximum, minimum, and mean
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print(f"Mean: {np.mean(arr):.2f}")

# Display elements at indices 1, 3, 5, ...
print("Elements at odd indices:", arr[1::2])

# Add 5 to every element using a vectorized operation
result = arr + 5
print("Array after adding 5:", result)
