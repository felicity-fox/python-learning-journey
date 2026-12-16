def student_grade(name,grade,bonus=0):
    final_grade=grade+bonus
    if final_grade>=10:
        status="Passed"
    else:
        status="Failed"
    return name,final_grade,status
print(student_grade("felicityfox",18,2))
print(student_grade(grade=12,name="Sara"))