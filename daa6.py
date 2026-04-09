def find_max_sorted(arr):
    if not arr:
        return None

    arr.sort()
    return arr[-1]

print(find_max_sorted([]))
print(find_max_sorted([5]))
print(find_max_sorted([3,3,3,3]))
