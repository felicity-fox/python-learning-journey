grades=[12,18,9,20,15,7,16,11,19,8]
passed=[]
failed=[]
count_passed=0
count_grades=0
total_grades=0
largest=grades[0]
for grade in grades:
    if grade>=10:
        passed.append(grade)
        count_passed+=1
    if grade<10:
        failed.append(grade)
    if grade>largest:
        largest=grade
for grade in grades:
    count_grades+=1
    total_grades+=grade
average=total_grades/count_grades
print(f"Passed:{passed}\nFailed:{failed}\nCount passed:{count_passed}\nAverage:{average}\nLargest:{largest}")