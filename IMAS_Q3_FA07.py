# 2D Array from Activity 1 (example: 3 students, 4 subjects)
scores = [
    [85, 90, 88, 92],   # Student 1
    [78, 81, 85, 80],   # Student 2
    [90, 93, 95, 89]    # Student 3
]

overall_max = scores[0][0]

for i in range(len(scores)):
    print("Student", i + 1, "scores:", scores[i])
    
    total = 0
    for j in range(len(scores[i])):
        total += scores[i][j]
        
        # Check for maximum value
        if scores[i][j] > overall_max:
            overall_max = scores[i][j]
    
    average = total / len(scores[i])
    
    print("Total:", total)
    print("Average:", average)
    print()

print("Highest score in the dataset:", overall_max)
