def sum_counts(nums):
    n = len(nums)
    total = 0
    for i in range(n):
        s = set()
        for j in range(i, n):
            s.add(nums[j])
            total += len(s) ** 2
    return total

print(sum_counts([1,2,1]))
