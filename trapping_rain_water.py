def water(height):
    w = 0
    l = 0
    r = len(height) - 1
    lmax = 0
    rmax = 0
    
    while l < r:
        if height[l] < height[r]:
            lmax = max(lmax, height[l])
            w += lmax - height[l]
            l += 1
        else:
            rmax = max(rmax, height[r])
            w += rmax - height[r]
            r -= 1
    return w

print(water([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))
print(water([4, 2, 0, 3, 2, 5]))
