grades=[18,9,15,7,20]
def analyze_student(grades):
    count_passed=0
    count_failed=0
    average=sum(grades)/len(grades)
    highest=max(grades)
    lowest=min(grades)
    for grade in grades:
        if grade>=10:
            count_passed+=1
        if grade<10:
            count_failed+=1
    return average,highest,lowest,count_passed,count_failed
average,highest,lowest,count_passed,count_failed=analyze_student(grades)
print(f"Average:{average}\nHighest:{highest}\nLowest:{lowest}\nPassed:{count_passed}\nFailed:{count_failed}")