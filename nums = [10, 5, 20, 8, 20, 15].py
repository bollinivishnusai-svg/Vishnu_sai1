nums = [10, 5, 20, 8, 20, 15]

first = second = float("-inf")
for n in nums:
    if n > first:
        second = first
        first = n
    elif n > second and n != first:
        second = n

print("Second largest number is:", second)
