nums = [1,1,1,2,3,4,5,6,4,3,2,5]

unique_nums = []

for n in nums:
    if n not in unique_nums:
        unique_nums.append(n)


print("unique numbers:", unique_nums)
