
marks = [70, 85, 90, 65, 80]

total = 0

for mark in marks:
    total += mark

average = total / len(marks)
highest = max(marks)

print("Average:", average)
print("Highest mark:", highest)

marks = [70, 85, 90, 65, 80]

total = 0
count =0

for mark in marks:
    total += mark
    
    if mark >= 80:
        count+=1

average = total / len(marks)
lowest = min(marks)


print("Average:", average)
print("lowest mark:",lowest)
print("Count",count)