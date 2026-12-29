def two_sum(nums, target):
    for i in range(len(nums)):
        value = target - nums[i]

        if value in nums and nums.index(value) != i:
            position = nums.index(value)
            return [i, position]

n = int(input("How many numbers? "))
nums = []

for i in range(n):
    value = int(input("Enter a number: "))
    nums.append(value)

target = int(input("Enter target: "))
result = two_sum(nums, target)

print("Original list:", nums)
print("Target:", target)
print("Indices:", result)