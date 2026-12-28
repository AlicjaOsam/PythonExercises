#Find the length of the longest substring without repeating characters in a given string.

def longest(word):
    seen = set()
    l = 0
    max_len = 0
    
    for r in range(len(word)):
        while(word[r] in seen):
            seen.remove(word[l])
            l += 1
        seen.add(word[r])
        max_len = max(max_len, r-l+1)
    
    return max_len


print(longest('aamellia'))
print(longest('kotulek'))
print(longest('kkkooodeeefnjrekokeded'))
