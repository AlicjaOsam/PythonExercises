# Determine whether an array contains at least one duplicate.

def check_duplicate(nums):
    seen = []
    
    for i in nums:
        if i in seen:
            return True
        seen.append(i)
    
    return False
    
print(check_duplicate([23,566,343,78,23]))
print(check_duplicate([566,343,78,23]))
print(check_duplicate([23,566,343,78,78]))
