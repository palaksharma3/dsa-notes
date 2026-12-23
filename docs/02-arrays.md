# 2. Arrays

## Traversal

Visiting each element of the array one by one.

```python
arr = [10, 20, 30, 40]

# By value
for x in arr:
    print(x)

# By index and value
for i, x in enumerate(arr):
    print(f"Index {i}: {x}")
```

## Insertion / Deletion

Adding or removing at the end is fast (`O(1)`), while doing it in the middle shifts elements (`O(n)`).

```python
arr = [10, 20, 30]

# Insertion
arr.append(40)      # Add to end -> [10, 20, 30, 40]
arr.insert(1, 15)   # Add at index 1 -> [10, 15, 20, 30, 40]

# Deletion
arr.pop()           # Remove from end -> [10, 15, 20, 30]
arr.pop(1)          # Remove at index 1 -> [10, 20, 30]
arr.remove(20)      # Remove first occurrence of 20 -> [10, 30]
```

## Prefix Sum

Precomputes cumulative sums so any subarray sum from index `l` to `r` takes `O(1)` time.

```python
arr = [2, 4, 6, 8, 10]

# Build prefix sum array
prefix = [0] * (len(arr) + 1)
for i in range(len(arr)):
    prefix[i + 1] = prefix[i] + arr[i]

# Sum of elements from index l to r (inclusive)
l, r = 1, 3
range_sum = prefix[r + 1] - prefix[l]
print(range_sum)  # 4 + 6 + 8 = 18
```

## Kadane’s Algorithm

Finds the maximum sum of any contiguous subarray in `O(n)` time.

```python
arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

curr_sum = arr[0]
max_sum = arr[0]

for x in arr[1:]:
    curr_sum = max(x, curr_sum + x)
    max_sum = max(max_sum, curr_sum)

print(max_sum)  # 6 (subarray [4, -1, 2, 1])
```

## Sliding Window

Maintains a moving window over the array to avoid recalculating overlapping elements. Example: maximum sum of any subarray of size `k`.

```python
arr = [2, 1, 5, 1, 3, 2]
k = 3

window_sum = sum(arr[:k])
max_sum = window_sum

for i in range(k, len(arr)):
    window_sum += arr[i] - arr[i - k]  # Add new element, drop old one
    max_sum = max(max_sum, window_sum)

print(max_sum)  # 9 (subarray [5, 1, 3])
```