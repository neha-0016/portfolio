def twoSum(nums, target):
    seen = {}

    for i, num in enumerate(nums):
        diff = target - num

        if diff in seen:
            return [seen[diff], i]

        seen[num] = i


# Example 1
nums = [2, 7, 11, 15]
target = 9
print(twoSum(nums, target))  # Output: [0, 1]

# Example 2
nums = [3, 2, 4]
target = 6
print(twoSum(nums, target))  # Output: [1, 2]