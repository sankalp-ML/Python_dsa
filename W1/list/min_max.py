arr = [i for i in range(1, 11)]

print(f"Max element: {max(arr)}, Min Element: {min(arr)}")

# Manual Way
max = arr[0]
for i in range(len(arr)):
    if arr[i] > max:
        max = arr[i]
print(max)

min = arr[0]
for i in range(len(arr)):
    if arr[i] < min:
        min = arr[i]
print(min)