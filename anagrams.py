# Determine if two strings are anagrams of each other by comparing character counts.

def anagram(s,t):
    if len(s) != len(t):
        return False
    letters = {}
    
    for i in s:
        letters[i] = letters.get(i, 0) + 1
        
    for i in t:
        if i not in letters or letters[i] == 0:
            return False
        letters[i] -= 1 
        
    return True
    
print(anagram(s = "anagram",t = "nagaram"))
print(anagram(s = "rat",t = "car"))
