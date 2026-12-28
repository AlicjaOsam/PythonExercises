#Given an array of integers and a target, return indices of two numbers that add up to the target.

def twoSum(nums, target):
    seen = {}
    
    for i, n in enumerate(nums):
        rest = target - n
        if rest in seen:
            return[seen[rest], i]
        seen[n] = i
    
    return []

nums = [2, 7, 11, 15]
target = 9  
print(twoSum(nums, target))
