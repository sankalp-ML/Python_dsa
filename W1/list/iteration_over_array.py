arr = [i for i in range(1, 11)]#list comprehension

# Standard
for x in arr:
    print(x)

# Index + Value
for index, value in enumerate(arr):
    print(f"index: {index}, value: {value}")

# Index-based
for i in range(len(arr)):
    print(arr[i])