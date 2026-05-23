arr = [i for i in range(1, 11)]

sum_ = 0
for i in arr:
    sum_ += i
print(f"Total Sum: {sum_}")

sum__=0
for i in range(len(arr)):
    if i % 2 == 0: # Chooses even indices, you get odd sum
        sum__ += arr[i]
print(sum__)
