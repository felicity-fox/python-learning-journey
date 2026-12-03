grades=[12,18,9,20,15,7,16,11,19,8,20,4,14]
count_grades=0
total_grades=0
above_average=[]
below_average=[]
count_above_average=0
count_grades_equal_average=0
count_passed=0
for grade in grades:
    count_grades+=1
    total_grades+=grade
average=total_grades/count_grades
for grade in grades:
    if grade>average:
        above_average.append(grade)
        count_above_average+=1
    if grade<average:
        below_average.append(grade)
    if grade==average:
        count_grades_equal_average+=1
    if grade>=10:
        count_passed+=1
percent_passed=count_passed/len(grades)*100
print(f"Above average:{above_average}\nBelow average:{below_average}\nCount above average:{count_above_average}\nCount grades equal average:{count_grades_equal_average}\nPercent passed:{percent_passed}")