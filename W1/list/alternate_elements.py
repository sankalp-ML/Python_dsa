arr = [i for i in range(1, 11)]

print(arr[::2])

# Manual Way
res = list()
for i in range(len(arr)):
    if i % 2 == 0:
        res.append(arr[i])
print(res)


#in a range of continuous numbers , there are odd numbers in even places and even numbers in odd places


