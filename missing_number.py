n = int(input("Enter n: "))

nums = set(map(int, input("Enter numbers: ").split()))

for i in range(1, 10):
    if i not in nums:
        print(i)

#repeated element in the list

nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 1, 2]
seen = set()
for num in nums:
    if num in seen:
        print(num)
    else:
        seen.add(num)