# Determine whether brackets are correctly opened and closed.

def isValid(brackets):
    parenthesis = {"]":"[", ")":"(", "}":"{"}
    stack = []
    
    for b in brackets:
        if b in parenthesis.keys():
            if not stack or stack[-1] != parenthesis[b]:
                return False
            stack.pop()
        else:
            stack.append(b)
            
    return len(stack) == 0

print(isValid("()[]{}"))
print(isValid("([)]"))
