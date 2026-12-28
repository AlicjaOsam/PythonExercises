#Given list of list with student name and marks. Return student with maximum average in O(n)

def max_average(students_marks):
    best_student = ""
    best_avg = 0
    
    for i in students_marks:
        name = i[0]
        marks = list(map(int, i[1:]))
        avg = sum(marks)/len(marks)
        if avg > best_avg:
            best_avg = avg
            best_student = name
            
    return best_student, best_avg

students = [
    ["Alice", "100", "50", "70"],
    ["Bob", "90", "90", "90"],
    ["Charlie", "80", "85", "95"]
]

print(max_average(students))
