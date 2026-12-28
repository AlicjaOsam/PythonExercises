#Given a collection of intervals, write a function to merge all overlapping intervals and return an array of the merged intervals.

def merge_intervals(intervals):
    intervals.sort()
    merged = []
    for i in intervals:
        if not merged or merged[-1][1] < i[0]:
            merged.append(i)
        else:
            merged[-1][1] = max(merged[-1][1], i[1])
    return merged

print(merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18],[1, 6], [8, 10], [15, 18]]))
