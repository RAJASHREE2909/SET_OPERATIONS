nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 1, 2]
seen = set()
for num in nums:
    if num in seen:
        print(num)
    else:
        seen.add(num)